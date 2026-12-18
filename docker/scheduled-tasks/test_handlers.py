import os
import unittest
from unittest.mock import Mock, call, patch

import app
import configuration

ENVIRONMENT = {
    "SUPERSET_URL": "https://superset.example/",
    "SUPERSET_USERNAME_PARAMETER": "service_username",
    "SUPERSET_PASSWORD_PARAMETER": "service_password",
}
CONFIGURATION = ("https://superset.example", "service-user", "secret")


class ConfigurationTests(unittest.TestCase):
    @patch.dict(os.environ, ENVIRONMENT)
    @patch.object(configuration.boto3, "client")
    def test_decrypts_parameters_on_every_invocation(self, client):
        ssm = client.return_value
        ssm.get_parameter.side_effect = [
            {"Parameter": {"Value": value}}
            for value in ("user", "password", "user", "rotated")
        ]

        self.assertEqual(
            configuration.load_configuration(),
            ("https://superset.example", "user", "password"),
        )
        self.assertEqual(
            configuration.load_configuration(),
            ("https://superset.example", "user", "rotated"),
        )
        self.assertEqual(
            ssm.get_parameter.call_args_list,
            [
                call(Name=name, WithDecryption=True)
                for name in ("service_username", "service_password") * 2
            ],
        )

    @patch.dict(os.environ, ENVIRONMENT)
    @patch.object(configuration.boto3, "client")
    def test_unconfigured_parameters_fail(self, client):
        for value in ("", "MANAGED_IN_CONSOLE"):
            with self.subTest(value=value):
                client.return_value.get_parameter.return_value = {
                    "Parameter": {"Value": value}
                }
                with self.assertRaisesRegex(RuntimeError, "has not been configured"):
                    configuration.load_configuration()

    @patch.dict(os.environ, ENVIRONMENT)
    @patch.object(configuration.boto3, "client")
    def test_ssm_errors_propagate(self, client):
        client.return_value.get_parameter.side_effect = PermissionError("AccessDenied")
        with self.assertRaises(PermissionError):
            configuration.load_configuration()


class HandlerTests(unittest.TestCase):
    @patch.object(app, "load_configuration", return_value=CONFIGURATION)
    @patch.object(app.requests, "Session")
    def test_authentication_failure_fails_invocation(self, session, load_configuration):
        session.return_value.__enter__.return_value.post.return_value.json.return_value = (
            {}
        )
        with self.assertRaisesRegex(RuntimeError, "Failed to authenticate"):
            app.handler({}, None)

    def assert_logged_in_with_configured_credentials(self, session):
        login = session.post.call_args_list[0]
        self.assertEqual(
            login.args, ("https://superset.example/api/v1/security/login",)
        )
        self.assertEqual(login.kwargs["json"]["username"], "service-user")
        self.assertEqual(login.kwargs["json"]["password"], "secret")

    @unittest.skipUnless(hasattr(app, "process_dashboard"), "cache-warmup image only")
    @patch.object(app, "load_configuration", return_value=CONFIGURATION)
    @patch.object(app.requests, "Session")
    def test_untagged_published_dashboard_is_tagged(
        self, session_factory, load_configuration
    ):
        session = session_factory.return_value.__enter__.return_value
        session.post.return_value.json.return_value = {"access_token": "token"}
        session.post.return_value.status_code = 201
        session.get.side_effect = [
            Mock(json=Mock(return_value={"result": "csrf"})),
            Mock(
                json=Mock(
                    return_value={"count": 1, "result": [{"id": 42, "published": True}]}
                )
            ),
            Mock(json=Mock(return_value={"result": {"tags": []}})),
        ]

        app.handler({}, None)

        load_configuration.assert_called_once_with()
        self.assert_logged_in_with_configured_credentials(session)
        self.assertEqual(session.post.call_count, 2)
        add_tag = session.post.call_args_list[1]
        self.assertEqual(add_tag.args, ("https://superset.example/api/v1/tag/3/42",))
        self.assertEqual(add_tag.kwargs["headers"]["X-CSRFToken"], "csrf")
        self.assertEqual(
            add_tag.kwargs["json"], {"properties": {"tags": ["cache-warmup"]}}
        )

    @unittest.skipUnless(
        hasattr(app, "test_dashboard_access"), "access-denied image only"
    )
    @patch.object(app, "load_configuration", return_value=CONFIGURATION)
    @patch.object(app.requests, "get")
    @patch.object(app.requests, "Session")
    def test_denied_dashboard_passes_invocation(
        self, session_factory, anonymous_get, load_configuration
    ):
        session = session_factory.return_value.__enter__.return_value
        session.post.return_value.json.return_value = {"access_token": "token"}
        session.get.return_value.json.return_value = {
            "count": 1,
            "result": [{"id": 42, "slug": "example"}],
        }
        anonymous_get.return_value.status_code = 403

        app.handler({}, None)

        load_configuration.assert_called_once_with()
        self.assert_logged_in_with_configured_credentials(session)
        anonymous_get.assert_called_once_with(
            "https://superset.example/d/example/42/",
            timeout=10,
            allow_redirects=False,
        )

    @unittest.skipUnless(hasattr(app, "process_dashboard"), "cache-warmup image only")
    @patch.object(app, "get_dashboard_details")
    @patch.object(app, "add_tag")
    def test_existing_tags_and_drafts_do_not_add_tags(self, add_tag, details):
        for published, tags in ((True, [{"name": "cache-warmup"}]), (False, [])):
            with self.subTest(published=published):
                details.return_value = {"tags": tags}
                self.assertTrue(
                    app.process_dashboard(
                        Mock(),
                        "https://superset.example",
                        "token",
                        "csrf",
                        {"id": 42, "published": published},
                        "cache-warmup",
                        "3",
                    )
                )
                add_tag.assert_not_called()

    @unittest.skipUnless(hasattr(app, "process_dashboard"), "cache-warmup image only")
    @patch.object(app, "load_configuration", return_value=CONFIGURATION)
    @patch.object(app, "authenticate", return_value="token")
    @patch.object(app, "get_csrf_token", return_value="csrf")
    @patch.object(
        app, "get_all_dashboards", return_value=[{"id": 42, "published": True}]
    )
    @patch.object(app.requests, "Session")
    def test_tag_failure_fails_invocation(self, session_factory, *mocks):
        session = session_factory.return_value.__enter__.return_value
        session.get.return_value.json.return_value = {"result": {"tags": []}}
        for request in (session.get, session.post):
            with self.subTest(request=request):
                request.return_value.raise_for_status.side_effect = (
                    app.requests.HTTPError()
                )
                with self.assertRaisesRegex(RuntimeError, "Failed to manage tags"):
                    app.handler({}, None)
                request.return_value.raise_for_status.side_effect = None

    @unittest.skipUnless(
        hasattr(app, "test_dashboard_access"), "access-denied image only"
    )
    @patch.object(app, "load_configuration", return_value=CONFIGURATION)
    @patch.object(app, "authenticate", return_value="token")
    @patch.object(
        app, "get_all_dashboards", return_value=[{"id": 42, "slug": "example"}]
    )
    @patch.object(app.requests, "get")
    def test_public_dashboard_fails_invocation(self, anonymous_get, *mocks):
        anonymous_get.return_value.status_code = 200
        with self.assertRaisesRegex(RuntimeError, "accessible without credentials"):
            app.handler({}, None)

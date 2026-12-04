resource "aws_acm_certificate" "superset" {
  domain_name               = var.domain
  subject_alternative_names = ["*.${var.domain}"]
  validation_method         = "DNS"
  key_algorithm             = "EC_secp384r1"

  tags = local.common_tags

  lifecycle {
    create_before_destroy = true
  }
}

resource "aws_route53_record" "superset_validation" {
  zone_id = aws_route53_zone.superset.zone_id

  for_each = {
    for dvo in aws_acm_certificate.superset.domain_validation_options : dvo.domain_name => {
      name   = dvo.resource_record_name
      record = dvo.resource_record_value
      type   = dvo.resource_record_type
    }
  }

  allow_overwrite = true
  name            = each.value.name
  records         = [each.value.record]
  type            = each.value.type
  ttl             = 60
}

resource "aws_acm_certificate_validation" "superset" {
  certificate_arn         = aws_acm_certificate.superset.arn
  validation_record_fqdns = [for record in aws_route53_record.superset_validation : record.fqdn]
}

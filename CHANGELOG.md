# Changelog

## [3.33.7](https://github.com/cds-snc/cds-superset/compare/v3.33.6...v3.33.7) (2026-12-29)


### Bug Fixes

* Worst test in suite ([#978](https://github.com/cds-snc/cds-superset/issues/978)) ([ed8f814](https://github.com/cds-snc/cds-superset/commit/ed8f814ea791dbafe7a27351bd256ced76a94845))


### Miscellaneous Chores

* **deps:** update all minor dependencies ([#981](https://github.com/cds-snc/cds-superset/issues/981)) ([960d158](https://github.com/cds-snc/cds-superset/commit/960d1582d987c2b4be4c8c52df44a6ea83e0d6d7))
* **deps:** update all non-major github action dependencies ([#980](https://github.com/cds-snc/cds-superset/issues/980)) ([e2d9f03](https://github.com/cds-snc/cds-superset/commit/e2d9f037ae2cad015ec5bd5a09881caa26cccdbc))
* **deps:** update all non-major github action dependencies ([#983](https://github.com/cds-snc/cds-superset/issues/983)) ([a80ea82](https://github.com/cds-snc/cds-superset/commit/a80ea8221851ab1c648726fd54cd8ac3734f8a61))
* **deps:** update dependency playwright to v1.66.1 ([#982](https://github.com/cds-snc/cds-superset/issues/982)) ([9ca4f93](https://github.com/cds-snc/cds-superset/commit/9ca4f932d780a94f37f4045a0a087e8c7366c062))

## [3.33.6](https://github.com/cds-snc/cds-superset/compare/v3.33.5...v3.33.6) (2026-12-14)


### Bug Fixes

* only allow user registration is using OAuth ([#977](https://github.com/cds-snc/cds-superset/issues/977)) ([effd781](https://github.com/cds-snc/cds-superset/commit/effd781c713968ebf2dfd484141601a914b5bf7f))


### Miscellaneous Chores

* **deps:** update all minor dependencies ([#976](https://github.com/cds-snc/cds-superset/issues/976)) ([9e3fef2](https://github.com/cds-snc/cds-superset/commit/9e3fef222f9ebb9de14ddb0ce2d15f84167dfe59))
* **deps:** update all non-major github action dependencies ([#975](https://github.com/cds-snc/cds-superset/issues/975)) ([b1f4f97](https://github.com/cds-snc/cds-superset/commit/b1f4f974207e268cbb8e1500d4da1554a06199e8))
* **deps:** update all patch dependencies ([#974](https://github.com/cds-snc/cds-superset/issues/974)) ([6722244](https://github.com/cds-snc/cds-superset/commit/6722244e314ace64ba0ab941794dae4d66cc304b))
* pin Terraform AWS provider verison ([#972](https://github.com/cds-snc/cds-superset/issues/972)) ([15c9d02](https://github.com/cds-snc/cds-superset/commit/15c9d02ad5c7281d4c97a16fbcfe234c9ce4bb74))

## [3.33.5](https://github.com/cds-snc/cds-superset/compare/v3.33.4...v3.33.5) (2026-12-07)


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#970](https://github.com/cds-snc/cds-superset/issues/970)) ([6e01088](https://github.com/cds-snc/cds-superset/commit/6e010887f2acba1c240d60b9d72856c135691ad8))

## [3.33.4](https://github.com/cds-snc/cds-superset/compare/v3.33.3...v3.33.4) (2026-12-04)


### Bug Fixes

* add Superset desired count and upgrade cert key algorithm ([#969](https://github.com/cds-snc/cds-superset/issues/969)) ([0609798](https://github.com/cds-snc/cds-superset/commit/06097983ea2b228f4ba042b55c5aa9b29cceaafa))


### Miscellaneous Chores

* scale up prod ECS tasks ([#967](https://github.com/cds-snc/cds-superset/issues/967)) ([401f079](https://github.com/cds-snc/cds-superset/commit/401f07918374f4d88cfe2c8fc684419938406637))

## [3.33.3](https://github.com/cds-snc/cds-superset/compare/v3.33.2...v3.33.3) (2026-12-03)


### Miscellaneous Chores

* upgrade to post-quantum SSL policy ([#965](https://github.com/cds-snc/cds-superset/issues/965)) ([5a652d3](https://github.com/cds-snc/cds-superset/commit/5a652d3308debc31482342caaa96c96dce78ab0a))

## [3.33.2](https://github.com/cds-snc/cds-superset/compare/v3.33.1...v3.33.2) (2026-12-02)


### Bug Fixes

* convert scheduled tasks to Lambda functions ([#963](https://github.com/cds-snc/cds-superset/issues/963)) ([7cb5338](https://github.com/cds-snc/cds-superset/commit/7cb5338ca69dd7b7f2a9c93b9a47f8d0ce170b38))

## [3.33.1](https://github.com/cds-snc/cds-superset/compare/v3.33.0...v3.33.1) (2026-12-01)


### Bug Fixes

* remove secrets from GitHub workflows ([#961](https://github.com/cds-snc/cds-superset/issues/961)) ([8ee96db](https://github.com/cds-snc/cds-superset/commit/8ee96db100804e4e131a6d969c1c0d9e8f16c224))

## [3.33.0](https://github.com/cds-snc/cds-superset/compare/v3.32.1...v3.33.0) (2026-11-30)


### Features

* add WAF IP blocklist ([#950](https://github.com/cds-snc/cds-superset/issues/950)) ([e74f96f](https://github.com/cds-snc/cds-superset/commit/e74f96ffe2958ea543995e1628dc795a8b0c74f9))


### Bug Fixes

* lower the scaling threshold for Superset ([#960](https://github.com/cds-snc/cds-superset/issues/960)) ([05fabe2](https://github.com/cds-snc/cds-superset/commit/05fabe21c832cdae48ef159985da18e856440b6e))
* switch to write-only SSM parameters ([#952](https://github.com/cds-snc/cds-superset/issues/952)) ([7061bb7](https://github.com/cds-snc/cds-superset/commit/7061bb75d105da5024f530c6539a19fe2f126053))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#955](https://github.com/cds-snc/cds-superset/issues/955)) ([e874c2c](https://github.com/cds-snc/cds-superset/commit/e874c2c13f6ccbcc133066c20b532782dec0a005))
* **deps:** lock file maintenance ([#959](https://github.com/cds-snc/cds-superset/issues/959)) ([acfde6d](https://github.com/cds-snc/cds-superset/commit/acfde6d2dd60b0f00d46c8baf1c0a3c293936376))
* **deps:** update all non-major github action dependencies ([#958](https://github.com/cds-snc/cds-superset/issues/958)) ([fe767a6](https://github.com/cds-snc/cds-superset/commit/fe767a6e424b6a6587b7a0c2cc784e543fdf687b))
* **deps:** update all patch dependencies ([#957](https://github.com/cds-snc/cds-superset/issues/957)) ([62b184e](https://github.com/cds-snc/cds-superset/commit/62b184e71edf2502b9e09031db910f3e537639c3))
* **deps:** update dependency authlib to v1.9.8 ([#954](https://github.com/cds-snc/cds-superset/issues/954)) ([02c3270](https://github.com/cds-snc/cds-superset/commit/02c327096e115997eb98760c4d31d377ebc339cc))
* **deps:** update dependency playwright to v1.65.2 ([#953](https://github.com/cds-snc/cds-superset/issues/953)) ([5643801](https://github.com/cds-snc/cds-superset/commit/5643801e72c3dab3590c6b4952494b28bfbdac87))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v14 ([#956](https://github.com/cds-snc/cds-superset/issues/956)) ([2aa0274](https://github.com/cds-snc/cds-superset/commit/2aa0274c630f01a1c5dc95abce716a6c239b144a))

## [3.32.1](https://github.com/cds-snc/cds-superset/compare/v3.32.0...v3.32.1) (2026-11-19)


### Bug Fixes

* remote write permissions from guest role ([#949](https://github.com/cds-snc/cds-superset/issues/949)) ([a5a1396](https://github.com/cds-snc/cds-superset/commit/a5a139691e5bcc3e93dbdc338ee0c80201e8dbc8))
* share workflow concurrency by environment ([#947](https://github.com/cds-snc/cds-superset/issues/947)) ([a654df8](https://github.com/cds-snc/cds-superset/commit/a654df8ca2c78ca376fe04f70372cec3493a58e0))

## [3.32.0](https://github.com/cds-snc/cds-superset/compare/v3.31.4...v3.32.0) (2026-11-18)


### Features

* **cache:** require encryption in transit and authentication ([#945](https://github.com/cds-snc/cds-superset/issues/945)) ([f9e5a4a](https://github.com/cds-snc/cds-superset/commit/f9e5a4ae74cfb18585abb437690a8854b35bcf2c))

## [3.31.4](https://github.com/cds-snc/cds-superset/compare/v3.31.3...v3.31.4) (2026-11-17)


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#941](https://github.com/cds-snc/cds-superset/issues/941)) ([9a398da](https://github.com/cds-snc/cds-superset/commit/9a398da1a12bba8b3069060652d8a07c6aa4a966))
* **deps:** update dependency authlib to v1.9.5 ([#942](https://github.com/cds-snc/cds-superset/issues/942)) ([cede604](https://github.com/cds-snc/cds-superset/commit/cede6041d9a9deafabdbebf2bdc94ba68c180a52))
* sync database version ([#944](https://github.com/cds-snc/cds-superset/issues/944)) ([882f9de](https://github.com/cds-snc/cds-superset/commit/882f9de017f934238f22d761ef6d22a1b86fc0cb))

## [3.31.3](https://github.com/cds-snc/cds-superset/compare/v3.31.2...v3.31.3) (2026-11-12)


### Bug Fixes

* bound allowed OAuth domain regex ([#939](https://github.com/cds-snc/cds-superset/issues/939)) ([2a1800b](https://github.com/cds-snc/cds-superset/commit/2a1800b6756df7b68fc480278928893eaa1ca270))

## [3.31.2](https://github.com/cds-snc/cds-superset/compare/v3.31.1...v3.31.2) (2026-11-09)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#937](https://github.com/cds-snc/cds-superset/issues/937)) ([1f35373](https://github.com/cds-snc/cds-superset/commit/1f35373b945dbfc8119f8520b501fbb02107421c))
* **deps:** update all minor dependencies ([#935](https://github.com/cds-snc/cds-superset/issues/935)) ([ef4047d](https://github.com/cds-snc/cds-superset/commit/ef4047dd90bb6a7e9723b30a9d5d2cd89376bb0a))
* **deps:** update all non-major github action dependencies ([#934](https://github.com/cds-snc/cds-superset/issues/934)) ([39b8b5a](https://github.com/cds-snc/cds-superset/commit/39b8b5ab8bef80c4d11e8529e0c2b179cc462bc1))
* **deps:** update dependency authlib to v1.9.2 ([#936](https://github.com/cds-snc/cds-superset/issues/936)) ([fe7d3b8](https://github.com/cds-snc/cds-superset/commit/fe7d3b8a88f3fa805e3ea640f2a6494543e9090c))

## [3.31.1](https://github.com/cds-snc/cds-superset/compare/v3.31.0...v3.31.1) (2026-11-02)


### Bug Fixes

* add ECR public pull through cache ([#933](https://github.com/cds-snc/cds-superset/issues/933)) ([6052005](https://github.com/cds-snc/cds-superset/commit/60520055cc3d8a43acb419bb4d5a8436d9ac09f5))
* switch to Athena managed query results ([#925](https://github.com/cds-snc/cds-superset/issues/925)) ([7ecb185](https://github.com/cds-snc/cds-superset/commit/7ecb185e80ff81a8bbd83f58b3fc7b4a8e07de23))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#923](https://github.com/cds-snc/cds-superset/issues/923)) ([40a032d](https://github.com/cds-snc/cds-superset/commit/40a032d1caa589be66f204ff15f15238c703f0cd))
* **deps:** lock file maintenance ([#932](https://github.com/cds-snc/cds-superset/issues/932)) ([7120b86](https://github.com/cds-snc/cds-superset/commit/7120b86c684867e9540982244ccdcbd53e889ef6))
* **deps:** update all minor dependencies ([#921](https://github.com/cds-snc/cds-superset/issues/921)) ([5ea028a](https://github.com/cds-snc/cds-superset/commit/5ea028a9b817cf7ea9c7c6c791ffed9cd49df7bc))
* **deps:** update all non-major github action dependencies ([#922](https://github.com/cds-snc/cds-superset/issues/922)) ([0af259e](https://github.com/cds-snc/cds-superset/commit/0af259ed3c67b389b7ba8df8d2a7031f582fa983))
* **deps:** update all non-major github action dependencies ([#930](https://github.com/cds-snc/cds-superset/issues/930)) ([3444f72](https://github.com/cds-snc/cds-superset/commit/3444f727ced2ec2cbf06b3d46ec765c1999fd331))
* **deps:** update dependency playwright to v1.64.1 ([#929](https://github.com/cds-snc/cds-superset/issues/929)) ([4d92bf1](https://github.com/cds-snc/cds-superset/commit/4d92bf11793a5283c66031c61a479474b5504e63))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v13 ([#927](https://github.com/cds-snc/cds-superset/issues/927)) ([7c8cd00](https://github.com/cds-snc/cds-superset/commit/7c8cd007d77359237ca0bd9113c0ac66caae0934))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v13.2.0 ([#931](https://github.com/cds-snc/cds-superset/issues/931)) ([975fe9c](https://github.com/cds-snc/cds-superset/commit/975fe9cea870fa7a6cb6b7bb36437127305d50a4))
* upgrade dns-proxy-action to v1.2.1 ([#926](https://github.com/cds-snc/cds-superset/issues/926)) ([3a4a7ba](https://github.com/cds-snc/cds-superset/commit/3a4a7ba6d8b5f091eb4211cb35dbac2e8af04502))

## [3.31.0](https://github.com/cds-snc/cds-superset/compare/v3.30.10...v3.31.0) (2026-10-24)


### Features

* send Superset role grants to Sentinel through the Logs Ingestion API ([#918](https://github.com/cds-snc/cds-superset/issues/918)) ([681963e](https://github.com/cds-snc/cds-superset/commit/681963ea0296e7c0ff747637a039804fec3345c9))

## [3.30.10](https://github.com/cds-snc/cds-superset/compare/v3.30.9...v3.30.10) (2026-10-21)


### Bug Fixes

* bump certifi, uv and pip for emSign CA incident ([#916](https://github.com/cds-snc/cds-superset/issues/916)) ([2c4bb6d](https://github.com/cds-snc/cds-superset/commit/2c4bb6d79cc54c1c37c621e8cf045b935044aaf9))

## [3.30.9](https://github.com/cds-snc/cds-superset/compare/v3.30.8...v3.30.9) (2026-10-19)


### Bug Fixes

* remove shield automatic response ([#906](https://github.com/cds-snc/cds-superset/issues/906)) ([eeee747](https://github.com/cds-snc/cds-superset/commit/eeee7470d1d5c28d45c53bfde77fab0b3b35f85b))
* upgrade to latest gen of cache nodes ([#911](https://github.com/cds-snc/cds-superset/issues/911)) ([f55ad92](https://github.com/cds-snc/cds-superset/commit/f55ad92a9b2c7afcde1ee89792fc5d18e54aaf5b))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#910](https://github.com/cds-snc/cds-superset/issues/910)) ([2b8ede3](https://github.com/cds-snc/cds-superset/commit/2b8ede3713a3d98f7ef0e17d8694e84670e563f7))
* **deps:** lock file maintenance ([#915](https://github.com/cds-snc/cds-superset/issues/915)) ([b2ca7e7](https://github.com/cds-snc/cds-superset/commit/b2ca7e775b26f1394c9aad6941b21b77567bdd9e))
* **deps:** update all minor dependencies ([#909](https://github.com/cds-snc/cds-superset/issues/909)) ([49ebe31](https://github.com/cds-snc/cds-superset/commit/49ebe31ea4217495cad53a826c1ba22725394255))
* **deps:** update all minor dependencies ([#914](https://github.com/cds-snc/cds-superset/issues/914)) ([ddfa4fc](https://github.com/cds-snc/cds-superset/commit/ddfa4fc3dd098fdfe6563e4ddda2b6a0b0b211cb))
* **deps:** update all non-major github action dependencies ([#908](https://github.com/cds-snc/cds-superset/issues/908)) ([3ef8d72](https://github.com/cds-snc/cds-superset/commit/3ef8d72ec0dd71d5522feb063f2a05ef92b7d3c6))
* **deps:** update all non-major github action dependencies ([#912](https://github.com/cds-snc/cds-superset/issues/912)) ([dd8db96](https://github.com/cds-snc/cds-superset/commit/dd8db969a755b835884c13613f8f97be16efe9b7))
* **deps:** update dependency black to v26.10.1 ([#913](https://github.com/cds-snc/cds-superset/issues/913)) ([0c9e66e](https://github.com/cds-snc/cds-superset/commit/0c9e66e671f3713e61d1043eda9c0aeadd75c518))

## [3.30.8](https://github.com/cds-snc/cds-superset/compare/v3.30.7...v3.30.8) (2026-10-05)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#904](https://github.com/cds-snc/cds-superset/issues/904)) ([69f4cc5](https://github.com/cds-snc/cds-superset/commit/69f4cc5657da822254c61d5743d505bba27b65c7))
* **deps:** update dependency flake8 to v7.4.1 ([#903](https://github.com/cds-snc/cds-superset/issues/903)) ([1c248d9](https://github.com/cds-snc/cds-superset/commit/1c248d96788a07e1c9dd9ff7cf8cb2058edb78c9))
* **deps:** update github/codeql-action action to v4.38.2 ([#902](https://github.com/cds-snc/cds-superset/issues/902)) ([3d4e9c7](https://github.com/cds-snc/cds-superset/commit/3d4e9c7ba3000dbc1fcb1da6bee26ea867314cba))

## [3.30.7](https://github.com/cds-snc/cds-superset/compare/v3.30.6...v3.30.7) (2026-09-28)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#900](https://github.com/cds-snc/cds-superset/issues/900)) ([220550b](https://github.com/cds-snc/cds-superset/commit/220550b69388fdcd43fbddb98976544596f0ac2e))
* **deps:** update all minor dependencies ([#898](https://github.com/cds-snc/cds-superset/issues/898)) ([eb5ffbf](https://github.com/cds-snc/cds-superset/commit/eb5ffbfcf06b27357f1cf246e6c7c1af6b0db88a))
* **deps:** update all non-major github action dependencies ([#899](https://github.com/cds-snc/cds-superset/issues/899)) ([d226bac](https://github.com/cds-snc/cds-superset/commit/d226bac5154b33e1e6db6cf7524da0a91124a229))

## [3.30.6](https://github.com/cds-snc/cds-superset/compare/v3.30.5...v3.30.6) (2026-09-21)


### Miscellaneous Chores

* **deps:** update actions/setup-python action to v7 ([#896](https://github.com/cds-snc/cds-superset/issues/896)) ([e1d69b9](https://github.com/cds-snc/cds-superset/commit/e1d69b9b910db5c88590802194342b241137461c))
* **deps:** update all non-major github action dependencies ([#894](https://github.com/cds-snc/cds-superset/issues/894)) ([db14370](https://github.com/cds-snc/cds-superset/commit/db14370520abb2a62bcbcaf9bdec118b90f5fed4))
* **deps:** update apache/superset:6.1.0 docker digest to 16b50bb ([#892](https://github.com/cds-snc/cds-superset/issues/892)) ([3a09f03](https://github.com/cds-snc/cds-superset/commit/3a09f035d41b627b79ba00493e86d78bb2e03165))
* **deps:** update dependency psycopg2-binary to v2.9.13 ([#893](https://github.com/cds-snc/cds-superset/issues/893)) ([f711384](https://github.com/cds-snc/cds-superset/commit/f711384d7a6bc21e9472399b4228316c10862f22))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v12 ([#897](https://github.com/cds-snc/cds-superset/issues/897)) ([a5db632](https://github.com/cds-snc/cds-superset/commit/a5db632b6eb4723144dfecf15f68c0580bed5c4b))

## [3.30.5](https://github.com/cds-snc/cds-superset/compare/v3.30.4...v3.30.5) (2026-09-14)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#891](https://github.com/cds-snc/cds-superset/issues/891)) ([c2245df](https://github.com/cds-snc/cds-superset/commit/c2245df8589af0229b03a9cf687f18c206958ea5))
* **deps:** update all non-major github action dependencies ([#886](https://github.com/cds-snc/cds-superset/issues/886)) ([561c0fa](https://github.com/cds-snc/cds-superset/commit/561c0faf6358033647e436ce1e175da7a1d6747f))
* **deps:** update dependency authlib to v1.8.0 ([#887](https://github.com/cds-snc/cds-superset/issues/887)) ([734a87d](https://github.com/cds-snc/cds-superset/commit/734a87d8703dd8abcb8cb8b087233028ac7a0f2a))
* **deps:** update dependency pyathena to v3.36.0 ([#890](https://github.com/cds-snc/cds-superset/issues/890)) ([ae60141](https://github.com/cds-snc/cds-superset/commit/ae60141436f8e539d9edd47b1a636eb878285700))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v11.4.7 ([#889](https://github.com/cds-snc/cds-superset/issues/889)) ([6db223c](https://github.com/cds-snc/cds-superset/commit/6db223c564422376efebcf6f873e59da0a1b31c7))

## [3.30.4](https://github.com/cds-snc/cds-superset/compare/v3.30.3...v3.30.4) (2026-08-31)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#883](https://github.com/cds-snc/cds-superset/issues/883)) ([a5812cf](https://github.com/cds-snc/cds-superset/commit/a5812cf435d2696eb182aee5ff17cfcba0f9a62a))
* **deps:** lock file maintenance ([#885](https://github.com/cds-snc/cds-superset/issues/885)) ([ed4920c](https://github.com/cds-snc/cds-superset/commit/ed4920cc85a4d1d17284d5b47b6415a75eae1194))
* **deps:** update all minor dependencies ([#882](https://github.com/cds-snc/cds-superset/issues/882)) ([4822fa4](https://github.com/cds-snc/cds-superset/commit/4822fa43568692410d780c122616f8b2fda2999a))
* **deps:** update all non-major github action dependencies ([#877](https://github.com/cds-snc/cds-superset/issues/877)) ([2ec89dc](https://github.com/cds-snc/cds-superset/commit/2ec89dc200b363e063dfd5d85e2a734b3789492c))
* **deps:** update all non-major github action dependencies ([#880](https://github.com/cds-snc/cds-superset/issues/880)) ([9cfb18d](https://github.com/cds-snc/cds-superset/commit/9cfb18d1f19b58cb76bd05917bf677ed1f74bf24))
* **deps:** update all non-major github action dependencies ([#884](https://github.com/cds-snc/cds-superset/issues/884)) ([7d9eee7](https://github.com/cds-snc/cds-superset/commit/7d9eee7ea5fe6576fa4b12121e5810f40029aa90))
* **deps:** update all patch dependencies ([#878](https://github.com/cds-snc/cds-superset/issues/878)) ([9d89403](https://github.com/cds-snc/cds-superset/commit/9d894033c66362b5b0cb587c35c530342b3c5490))
* **deps:** update dependency pyathena to v3.35.4 ([#881](https://github.com/cds-snc/cds-superset/issues/881)) ([6bece2e](https://github.com/cds-snc/cds-superset/commit/6bece2e484453f50b8c3e7fab66c90fa341d1617))

## [3.30.3](https://github.com/cds-snc/cds-superset/compare/v3.30.2...v3.30.3) (2026-07-27)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#875](https://github.com/cds-snc/cds-superset/issues/875)) ([2289798](https://github.com/cds-snc/cds-superset/commit/2289798ed4339731ed32cea8bc638467e7e7fb52))
* **deps:** update all non-major github action dependencies ([#872](https://github.com/cds-snc/cds-superset/issues/872)) ([7e33733](https://github.com/cds-snc/cds-superset/commit/7e3373352edc74fd98d8fa4c2aa309b7a5d4f8f0))
* **deps:** update dependency pyathena to v3.35.2 ([#874](https://github.com/cds-snc/cds-superset/issues/874)) ([465ed1e](https://github.com/cds-snc/cds-superset/commit/465ed1e2dfb4d62831f4d6954541fa7bb7492864))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v11.4.4 ([#873](https://github.com/cds-snc/cds-superset/issues/873)) ([eaf7713](https://github.com/cds-snc/cds-superset/commit/eaf7713bd5876943b43dfc7719ec6e6f479d7950))

## [3.30.2](https://github.com/cds-snc/cds-superset/compare/v3.30.1...v3.30.2) (2026-07-13)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#870](https://github.com/cds-snc/cds-superset/issues/870)) ([b6aabc0](https://github.com/cds-snc/cds-superset/commit/b6aabc00cc95a1890ff1a59c1607abaab737df1e))
* **deps:** update actions/checkout action to v7 ([#864](https://github.com/cds-snc/cds-superset/issues/864)) ([cc509c5](https://github.com/cds-snc/cds-superset/commit/cc509c508a067220478b97d8e68dfc4a5c444066))
* **deps:** update actions/create-github-app-token action to v3 ([#865](https://github.com/cds-snc/cds-superset/issues/865)) ([b512608](https://github.com/cds-snc/cds-superset/commit/b512608601f99936ddec7e8e34bb378c9dc3ecab))
* **deps:** update actions/dependency-review-action action to v5 ([#866](https://github.com/cds-snc/cds-superset/issues/866)) ([c5486c3](https://github.com/cds-snc/cds-superset/commit/c5486c387be89640740cc2f80785e46a4eca99e7))
* **deps:** update all minor dependencies ([#868](https://github.com/cds-snc/cds-superset/issues/868)) ([a8e1fb4](https://github.com/cds-snc/cds-superset/commit/a8e1fb4df79d74240e13cccd3d802364239270fb))
* **deps:** update all non-major github action dependencies ([#869](https://github.com/cds-snc/cds-superset/issues/869)) ([8b61a62](https://github.com/cds-snc/cds-superset/commit/8b61a627ce919c0678492adfb2bc0e1fa8f62674))
* **deps:** update googleapis/release-please-action action to v5 ([#867](https://github.com/cds-snc/cds-superset/issues/867)) ([9780b34](https://github.com/cds-snc/cds-superset/commit/9780b34d5662f075e9d1fdd8f6f86642cfc1969b))

## [3.30.1](https://github.com/cds-snc/cds-superset/compare/v3.30.0...v3.30.1) (2026-07-06)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#862](https://github.com/cds-snc/cds-superset/issues/862)) ([34d4e03](https://github.com/cds-snc/cds-superset/commit/34d4e035be613399a97eb81bb424ef637063a17f))
* **deps:** update all non-major github action dependencies ([#861](https://github.com/cds-snc/cds-superset/issues/861)) ([72d16a4](https://github.com/cds-snc/cds-superset/commit/72d16a4898eddd86160fd1b7f78991a9d266bc3b))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 6c9ed5e ([#859](https://github.com/cds-snc/cds-superset/issues/859)) ([72af84b](https://github.com/cds-snc/cds-superset/commit/72af84b23b2084448667b5d9a81f0a14e8400bee))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v11.3.6 ([#860](https://github.com/cds-snc/cds-superset/issues/860)) ([fd4cf58](https://github.com/cds-snc/cds-superset/commit/fd4cf58309169ae022f6128102a1891511131a40))

## [3.30.0](https://github.com/cds-snc/cds-superset/compare/v3.29.2...v3.30.0) (2026-06-29)


### Features

* version bump ([#853](https://github.com/cds-snc/cds-superset/issues/853)) ([6a07d8c](https://github.com/cds-snc/cds-superset/commit/6a07d8cb3679294ca303f7ff55061be98d3b126c))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#856](https://github.com/cds-snc/cds-superset/issues/856)) ([3db0e51](https://github.com/cds-snc/cds-superset/commit/3db0e51950fdf93c96147c13d6a76daaae1a0878))
* **deps:** update all non-major github action dependencies ([#855](https://github.com/cds-snc/cds-superset/issues/855)) ([20b879f](https://github.com/cds-snc/cds-superset/commit/20b879f904d8d585a28642fcaed4a6b76cd6c080))

## [3.29.2](https://github.com/cds-snc/cds-superset/compare/v3.29.1...v3.29.2) (2026-06-22)


### Miscellaneous Chores

* **deps:** update all minor dependencies to v3.32.0 ([#851](https://github.com/cds-snc/cds-superset/issues/851)) ([b951531](https://github.com/cds-snc/cds-superset/commit/b951531042f7c885c134cfd119d0659ac87d7c6a))
* **deps:** update all non-major github action dependencies to v2.1.6 ([#850](https://github.com/cds-snc/cds-superset/issues/850)) ([b142b53](https://github.com/cds-snc/cds-superset/commit/b142b539dcffc70efb5987ddf96deccb670bd3ff))
* **deps:** update docker pin digests ([#849](https://github.com/cds-snc/cds-superset/issues/849)) ([504b067](https://github.com/cds-snc/cds-superset/commit/504b06758d3e7514e0e410db17426c8d17d67fa7))

## [3.29.1](https://github.com/cds-snc/cds-superset/compare/v3.29.0...v3.29.1) (2026-06-15)


### Bug Fixes

* added missing permissions ([#846](https://github.com/cds-snc/cds-superset/issues/846)) ([3fc654e](https://github.com/cds-snc/cds-superset/commit/3fc654e37a05ca9dad33b8838586c669f9a847b8))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#843](https://github.com/cds-snc/cds-superset/issues/843)) ([0caf651](https://github.com/cds-snc/cds-superset/commit/0caf651df6b02c9f6e08fd16beed40458e208d43))
* **deps:** update all non-major github action dependencies ([#842](https://github.com/cds-snc/cds-superset/issues/842)) ([6e804ae](https://github.com/cds-snc/cds-superset/commit/6e804ae75ecb19dc6670c325adb19a21f8419265))
* **deps:** update all non-major github action dependencies ([#847](https://github.com/cds-snc/cds-superset/issues/847)) ([10cfa62](https://github.com/cds-snc/cds-superset/commit/10cfa62823733ea2a1c60cea13b9e65b7123df20))
* **deps:** update all patch dependencies to v3.31.1 ([#848](https://github.com/cds-snc/cds-superset/issues/848)) ([e80151f](https://github.com/cds-snc/cds-superset/commit/e80151ff45b4afd68afd5a077b8f1545dc183b86))

## [3.29.0](https://github.com/cds-snc/cds-superset/compare/v3.28.0...v3.29.0) (2026-06-08)


### Features

* github workflow static analysis ([#837](https://github.com/cds-snc/cds-superset/issues/837)) ([8bb0837](https://github.com/cds-snc/cds-superset/commit/8bb0837b257fc3a563284534e1920f62b2a9cc1c))


### Bug Fixes

* added missing permissions ([#839](https://github.com/cds-snc/cds-superset/issues/839)) ([926d225](https://github.com/cds-snc/cds-superset/commit/926d225d7bdd410b06d6f6cabc20d161646674d9))
* updated ja4 rules ([#840](https://github.com/cds-snc/cds-superset/issues/840)) ([b59c9f1](https://github.com/cds-snc/cds-superset/commit/b59c9f1bf65413d1ab939048bbec90dce5e5b49b))


### Miscellaneous Chores

* add SSC CBR ID tags ([#841](https://github.com/cds-snc/cds-superset/issues/841)) ([1631f61](https://github.com/cds-snc/cds-superset/commit/1631f61be0f9017b15490f5827e782e0efc1e305))

## [3.28.0](https://github.com/cds-snc/cds-superset/compare/v3.27.1...v3.28.0) (2026-06-01)


### Features

* least privileged docker oidc roles ([#819](https://github.com/cds-snc/cds-superset/issues/819)) ([10e0751](https://github.com/cds-snc/cds-superset/commit/10e0751150609631ad7e8e6927cefdff85e9cd46))
* replace workflow_run triggers with workflow_call ([#833](https://github.com/cds-snc/cds-superset/issues/833)) ([8e2c438](https://github.com/cds-snc/cds-superset/commit/8e2c438f425b85f100d3adeaefd470943cb2c517))


### Bug Fixes

* grant ecs:RunTask permission ([#826](https://github.com/cds-snc/cds-superset/issues/826)) ([99a6948](https://github.com/cds-snc/cds-superset/commit/99a694892e4a6ee60ae5410a03acb965f457f827))
* remove OAUTH label ([#832](https://github.com/cds-snc/cds-superset/issues/832)) ([ead7333](https://github.com/cds-snc/cds-superset/commit/ead73330e2344c0ebb5a7bc29e0cd662f615ccd2))
* SSO GC Platform URL ([#831](https://github.com/cds-snc/cds-superset/issues/831)) ([78eb0f7](https://github.com/cds-snc/cds-superset/commit/78eb0f78da8ce25b4c950ddd7bddd6689d552f2f))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#824](https://github.com/cds-snc/cds-superset/issues/824)) ([7d0110b](https://github.com/cds-snc/cds-superset/commit/7d0110b85b21aa1207f5ace9bc5eb2bb20e87793))
* **deps:** lock file maintenance ([#830](https://github.com/cds-snc/cds-superset/issues/830)) ([81acec5](https://github.com/cds-snc/cds-superset/commit/81acec543d6d33cd3148e1882df3ac045991adc4))
* **deps:** lock file maintenance ([#836](https://github.com/cds-snc/cds-superset/issues/836)) ([54d3dc1](https://github.com/cds-snc/cds-superset/commit/54d3dc12e19778a746b644e97687ee1038978f1d))
* **deps:** update all minor dependencies ([#829](https://github.com/cds-snc/cds-superset/issues/829)) ([ae7ef56](https://github.com/cds-snc/cds-superset/commit/ae7ef568e89256f23e0fcf43d938ea17173c1a36))
* **deps:** update all non-major github action dependencies ([#822](https://github.com/cds-snc/cds-superset/issues/822)) ([daa7829](https://github.com/cds-snc/cds-superset/commit/daa782939122b64824d05acb30d64bf9fc3526af))
* **deps:** update dependency authlib to v1.7.1 [security] ([#817](https://github.com/cds-snc/cds-superset/issues/817)) ([c6a9817](https://github.com/cds-snc/cds-superset/commit/c6a9817448d83d54eb98302bd251857ad895a162))
* **deps:** update dependency authlib to v1.7.2 ([#823](https://github.com/cds-snc/cds-superset/issues/823)) ([fea80ed](https://github.com/cds-snc/cds-superset/commit/fea80edfd805bab9d2ceae9ae6ade298dc7e5672))
* **deps:** update dependency pyathena to v3.31.0 ([#835](https://github.com/cds-snc/cds-superset/issues/835)) ([6cbd725](https://github.com/cds-snc/cds-superset/commit/6cbd7254f98eed185837c3b1b68b75e3a4480f3b))
* **deps:** update github/codeql-action action to v4.35.5 ([#828](https://github.com/cds-snc/cds-superset/issues/828)) ([aa1e66c](https://github.com/cds-snc/cds-superset/commit/aa1e66c2f6321a56f264ea068b906f1dd00c1b7e))
* **deps:** update github/codeql-action action to v4.36.0 ([#834](https://github.com/cds-snc/cds-superset/issues/834)) ([9c3acd9](https://github.com/cds-snc/cds-superset/commit/9c3acd91af8aed5a19a192474ec52cef843bf352))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 931914d ([#827](https://github.com/cds-snc/cds-superset/issues/827)) ([9209866](https://github.com/cds-snc/cds-superset/commit/9209866f5cb77de942e67087a782f0e45138d612))

## [3.27.1](https://github.com/cds-snc/cds-superset/compare/v3.27.0...v3.27.1) (2026-05-11)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#815](https://github.com/cds-snc/cds-superset/issues/815)) ([c1215dc](https://github.com/cds-snc/cds-superset/commit/c1215dc952b1201d486821b1a258d9bf3f908af2))
* **deps:** update all non-major github action dependencies ([#813](https://github.com/cds-snc/cds-superset/issues/813)) ([7a4be80](https://github.com/cds-snc/cds-superset/commit/7a4be80873aa50b3466643413f16ae697ca7fd63))
* **deps:** update dependency playwright to v1.59.0 ([#814](https://github.com/cds-snc/cds-superset/issues/814)) ([57df390](https://github.com/cds-snc/cds-superset/commit/57df3903d4b51cc22da2049956e210e9132b09fe))

## [3.27.0](https://github.com/cds-snc/cds-superset/compare/v3.26.8...v3.27.0) (2026-05-04)


### Features

* update firewall rules ([#808](https://github.com/cds-snc/cds-superset/issues/808)) ([beee926](https://github.com/cds-snc/cds-superset/commit/beee926b469bcffd4fc9c5e4e6864d4573102d28))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#812](https://github.com/cds-snc/cds-superset/issues/812)) ([77a9c78](https://github.com/cds-snc/cds-superset/commit/77a9c78b5cc2a88dcd2ab49152b7e4ad8c99e5cb))
* **deps:** update all non-major github action dependencies ([#811](https://github.com/cds-snc/cds-superset/issues/811)) ([dde880d](https://github.com/cds-snc/cds-superset/commit/dde880dfcca04aa82d29bd8d8ee899b5ebf280e5))
* **deps:** update dependency psycopg2-binary to v2.9.12 ([#810](https://github.com/cds-snc/cds-superset/issues/810)) ([5dc01d7](https://github.com/cds-snc/cds-superset/commit/5dc01d7294e827cc33b67315227b00eb7f6a049c))

## [3.26.8](https://github.com/cds-snc/cds-superset/compare/v3.26.7...v3.26.8) (2026-04-27)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#806](https://github.com/cds-snc/cds-superset/issues/806)) ([6f0b8df](https://github.com/cds-snc/cds-superset/commit/6f0b8dff2084a3e6cd0d6f9abcbd129dbfa9276d))
* **deps:** update all non-major github action dependencies ([#803](https://github.com/cds-snc/cds-superset/issues/803)) ([d89eb1f](https://github.com/cds-snc/cds-superset/commit/d89eb1f021d9abfb150f52fdab0553130abc35e7))
* **deps:** update dependency authlib to v1.7.0 ([#804](https://github.com/cds-snc/cds-superset/issues/804)) ([e81a381](https://github.com/cds-snc/cds-superset/commit/e81a3812c0528a001a43e39b429d8a41920755ae))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 5139be2 ([#802](https://github.com/cds-snc/cds-superset/issues/802)) ([673fdb7](https://github.com/cds-snc/cds-superset/commit/673fdb716e18ce023ffda270d7ecfff4b21ffc92))

## [3.26.7](https://github.com/cds-snc/cds-superset/compare/v3.26.6...v3.26.7) (2026-04-24)


### Bug Fixes

* allo WriteData to write Annotations ([#800](https://github.com/cds-snc/cds-superset/issues/800)) ([465aeef](https://github.com/cds-snc/cds-superset/commit/465aeefbc890b3c9c627f6e9b05b5a29c7ed5bb9))

## [3.26.6](https://github.com/cds-snc/cds-superset/compare/v3.26.5...v3.26.6) (2026-04-20)


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#798](https://github.com/cds-snc/cds-superset/issues/798)) ([bd835d6](https://github.com/cds-snc/cds-superset/commit/bd835d626bd2d038a74158087b3f0a238141d0fd))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.11.4 ([#797](https://github.com/cds-snc/cds-superset/issues/797)) ([1f24305](https://github.com/cds-snc/cds-superset/commit/1f2430591160813dfbb1fae32da1ba44fe187a70))

## [3.26.5](https://github.com/cds-snc/cds-superset/compare/v3.26.4...v3.26.5) (2026-04-17)


### Miscellaneous Chores

* **deps:** update dependency authlib to v1.6.11 [security] ([#795](https://github.com/cds-snc/cds-superset/issues/795)) ([e262f05](https://github.com/cds-snc/cds-superset/commit/e262f05383eec405d428dbdef099e934360e5eda))

## [3.26.4](https://github.com/cds-snc/cds-superset/compare/v3.26.3...v3.26.4) (2026-04-13)


### Bug Fixes

* add DNS proxy action to workflows that were missed ([#791](https://github.com/cds-snc/cds-superset/issues/791)) ([bfa9da4](https://github.com/cds-snc/cds-superset/commit/bfa9da43b78c101cb338c5e69530ca9489363a9f))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#788](https://github.com/cds-snc/cds-superset/issues/788)) ([34f5877](https://github.com/cds-snc/cds-superset/commit/34f5877dde89151d06d358561b7257914d20788a))
* **deps:** lock file maintenance ([#794](https://github.com/cds-snc/cds-superset/issues/794)) ([f1e80ec](https://github.com/cds-snc/cds-superset/commit/f1e80ec299b78a0f4d5fb7fac35e46f45f9d44a0))
* **deps:** update all non-major github action dependencies ([#786](https://github.com/cds-snc/cds-superset/issues/786)) ([e56cdbc](https://github.com/cds-snc/cds-superset/commit/e56cdbc785d12667f167d724499c2f020ed628ff))
* **deps:** update all patch dependencies ([#787](https://github.com/cds-snc/cds-superset/issues/787)) ([851d133](https://github.com/cds-snc/cds-superset/commit/851d13343877f74993f3b0959b069a5c315a2eea))
* **deps:** update aws-actions/amazon-ecr-login action to v2.1.2 ([#792](https://github.com/cds-snc/cds-superset/issues/792)) ([460d765](https://github.com/cds-snc/cds-superset/commit/460d765c4abbeec2333be3cff397f251ffbedd3d))
* **deps:** update cds-snc/dns-proxy-action digest to 9ad7931 ([#789](https://github.com/cds-snc/cds-superset/issues/789)) ([efd38fb](https://github.com/cds-snc/cds-superset/commit/efd38fb4255eba4facec6b569facd28e3db6ece8))
* **deps:** update cds-snc/terraform-plan action to v5 ([#785](https://github.com/cds-snc/cds-superset/issues/785)) ([4d3801f](https://github.com/cds-snc/cds-superset/commit/4d3801fcbb1a6ef30df8f0250268d5489e518ddc))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.11.3 ([#793](https://github.com/cds-snc/cds-superset/issues/793)) ([ed5dafc](https://github.com/cds-snc/cds-superset/commit/ed5dafcc6bc7465f33f9ccf427df713014df68cf))
* synced file(s) with cds-snc/site-reliability-engineering ([#783](https://github.com/cds-snc/cds-superset/issues/783)) ([20ca046](https://github.com/cds-snc/cds-superset/commit/20ca0469e82fb0610f2383a388f4d4aba103f84d))
* upgrade terraform-tools-setup action ([#782](https://github.com/cds-snc/cds-superset/issues/782)) ([2ffeed1](https://github.com/cds-snc/cds-superset/commit/2ffeed1555b7419b421f6de55db57096afbde572))

## [3.26.3](https://github.com/cds-snc/cds-superset/compare/v3.26.2...v3.26.3) (2026-03-30)


### Bug Fixes

* switch to scanning a locally built image ([#778](https://github.com/cds-snc/cds-superset/issues/778)) ([e67e576](https://github.com/cds-snc/cds-superset/commit/e67e57600c5724f3a7550bb318d4e272522b4c11))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#781](https://github.com/cds-snc/cds-superset/issues/781)) ([4e16a8b](https://github.com/cds-snc/cds-superset/commit/4e16a8b537ee49ea4bb0103363e941a289fbacb7))
* **deps:** update all non-major github action dependencies ([#780](https://github.com/cds-snc/cds-superset/issues/780)) ([6a0a7be](https://github.com/cds-snc/cds-superset/commit/6a0a7be8bba02a3dfd7619574d29445f59e96a73))

## [3.26.2](https://github.com/cds-snc/cds-superset/compare/v3.26.1...v3.26.2) (2026-03-23)


### Bug Fixes

* remove RDS proxy from architecture diagram ([#767](https://github.com/cds-snc/cds-superset/issues/767)) ([f5c272b](https://github.com/cds-snc/cds-superset/commit/f5c272b805ed95e27377d4ff393fa0ce978c382e))
* strictly validate the contents of version.txt ([#769](https://github.com/cds-snc/cds-superset/issues/769)) ([8f84d84](https://github.com/cds-snc/cds-superset/commit/8f84d8498cd4bdcc1f0bb42b2b65b83482b588cc))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#774](https://github.com/cds-snc/cds-superset/issues/774)) ([7c87234](https://github.com/cds-snc/cds-superset/commit/7c8723496286e2a47c4c98f855e373d920b81982))
* **deps:** lock file maintenance ([#776](https://github.com/cds-snc/cds-superset/issues/776)) ([e74bd97](https://github.com/cds-snc/cds-superset/commit/e74bd977cc6278094a8851eef012a5efa1783058))
* **deps:** update all non-major github action dependencies ([#773](https://github.com/cds-snc/cds-superset/issues/773)) ([5e00c67](https://github.com/cds-snc/cds-superset/commit/5e00c671d3d269edf0119a6ae415904bf59c1559))
* **deps:** update all non-major github action dependencies ([#775](https://github.com/cds-snc/cds-superset/issues/775)) ([ef49e5d](https://github.com/cds-snc/cds-superset/commit/ef49e5d17083f442c2508898af04c4046e24906a))
* **deps:** update dependency black to v26.3.1 [security] ([#771](https://github.com/cds-snc/cds-superset/issues/771)) ([a5e84a9](https://github.com/cds-snc/cds-superset/commit/a5e84a98b6caf21ba683aa1113eab169ba10308a))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to c4a714f ([#772](https://github.com/cds-snc/cds-superset/issues/772)) ([dd9c5d2](https://github.com/cds-snc/cds-superset/commit/dd9c5d253330a60d0edd1a064384e0e45369edfa))
* synced local '.github/workflows/export_github_data.yml' with remote 'tools/sre_file_sync/export_github_data.yml' ([#770](https://github.com/cds-snc/cds-superset/issues/770)) ([c4ca5a4](https://github.com/cds-snc/cds-superset/commit/c4ca5a4e1f055fa4596a9aa83187e75012fe2481))

## [3.26.1](https://github.com/cds-snc/cds-superset/compare/v3.26.0...v3.26.1) (2026-03-09)


### Bug Fixes

* remove extra quote ([#765](https://github.com/cds-snc/cds-superset/issues/765)) ([14041b9](https://github.com/cds-snc/cds-superset/commit/14041b935838b7a3da72a0450884b01689fdc5de))

## [3.26.0](https://github.com/cds-snc/cds-superset/compare/v3.25.2...v3.26.0) (2026-03-09)


### Features

* support GitHub PR revert of prod deploys ([#761](https://github.com/cds-snc/cds-superset/issues/761)) ([f846e8e](https://github.com/cds-snc/cds-superset/commit/f846e8e7ef88f48fa62ee730eb182615fb27dcbb))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#762](https://github.com/cds-snc/cds-superset/issues/762)) ([481d923](https://github.com/cds-snc/cds-superset/commit/481d923e120dfa9243192c623c73c08ecabbb942))
* **deps:** update all non-major github action dependencies ([#759](https://github.com/cds-snc/cds-superset/issues/759)) ([72cc9c7](https://github.com/cds-snc/cds-superset/commit/72cc9c7c59a3b4a00ed993e82c6848403ee62474))
* **deps:** update dependency authlib to v1.6.9 ([#755](https://github.com/cds-snc/cds-superset/issues/755)) ([620504a](https://github.com/cds-snc/cds-superset/commit/620504a48d0823f2c75a6450decb3ecb94c99abe))
* **deps:** update dependency pyathena to v3.30.0 ([#760](https://github.com/cds-snc/cds-superset/issues/760)) ([611cadf](https://github.com/cds-snc/cds-superset/commit/611cadfcbe5c0aab915420280acebd2c8328c16b))
* remove the OIDC release role ([#764](https://github.com/cds-snc/cds-superset/issues/764)) ([11e829f](https://github.com/cds-snc/cds-superset/commit/11e829fa4d91c021480b5bf380cf061175a286d9))

## [3.25.2](https://github.com/cds-snc/cds-superset/compare/v3.25.1...v3.25.2) (2026-03-04)


### Bug Fixes

* build Docker image on correct architecture ([#756](https://github.com/cds-snc/cds-superset/issues/756)) ([6c1ceb5](https://github.com/cds-snc/cds-superset/commit/6c1ceb5585a4c10a72f7bdb5b5e56a96992e1fa0))
* split the Docker SBOM action into new workflow ([#754](https://github.com/cds-snc/cds-superset/issues/754)) ([7ae5182](https://github.com/cds-snc/cds-superset/commit/7ae5182a25baa5744101c7bd427119c8298ac451))


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#751](https://github.com/cds-snc/cds-superset/issues/751)) ([377669a](https://github.com/cds-snc/cds-superset/commit/377669a7a2aaf08a987447412ca43f4cf0f39189))
* **deps:** update aws-actions/configure-aws-credentials action to v6 ([#749](https://github.com/cds-snc/cds-superset/issues/749)) ([8feaf5a](https://github.com/cds-snc/cds-superset/commit/8feaf5a8b6b5d047faa6407c422fc241c81124b1))
* **deps:** update cds-snc/security-tools action to v4 ([#753](https://github.com/cds-snc/cds-superset/issues/753)) ([95b7020](https://github.com/cds-snc/cds-superset/commit/95b702099f048036c1bc5ece100857ac7f955325))
* **deps:** update cds-snc/security-tools digest to 50aceef ([#757](https://github.com/cds-snc/cds-superset/issues/757)) ([473086a](https://github.com/cds-snc/cds-superset/commit/473086a4e5073dc6ae4b6123761b77230eb5646c))
* **deps:** update dependency pyathena to v3.29.3 ([#752](https://github.com/cds-snc/cds-superset/issues/752)) ([41c9ec8](https://github.com/cds-snc/cds-superset/commit/41c9ec8fe1367106b4c791addf1204a738041d40))
* trigger apply to update security.txt ([#758](https://github.com/cds-snc/cds-superset/issues/758)) ([486d7e1](https://github.com/cds-snc/cds-superset/commit/486d7e1099b4ed8bece8a9d2b70866502e65c411))

## [3.25.1](https://github.com/cds-snc/cds-superset/compare/v3.25.0...v3.25.1) (2026-02-23)


### Bug Fixes

* Resolve Glue database matching inconsistency between prod and staging ([#747](https://github.com/cds-snc/cds-superset/issues/747)) ([1d3325e](https://github.com/cds-snc/cds-superset/commit/1d3325e62646235fcea6629a5e6439cbeb1a83eb))

## [3.25.0](https://github.com/cds-snc/cds-superset/compare/v3.24.1...v3.25.0) (2026-02-23)


### Features

* add unified database ([#743](https://github.com/cds-snc/cds-superset/issues/743)) ([48d4fc6](https://github.com/cds-snc/cds-superset/commit/48d4fc6bea729ca30c8ac53760c70f47b7d65a08))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#746](https://github.com/cds-snc/cds-superset/issues/746)) ([ff3e672](https://github.com/cds-snc/cds-superset/commit/ff3e67218412751a76077a697af17b41c9301d4c))
* **deps:** update all non-major github action dependencies ([#744](https://github.com/cds-snc/cds-superset/issues/744)) ([39b2cad](https://github.com/cds-snc/cds-superset/commit/39b2cad0a6976fcb38665ff16376f48e2a30ef95))
* **deps:** update all patch dependencies ([#745](https://github.com/cds-snc/cds-superset/issues/745)) ([2abbe25](https://github.com/cds-snc/cds-superset/commit/2abbe25cf56ae7468c2e8c922fce3532f973b587))
* synced local '.github/workflows/export_github_data.yml' with remote 'tools/sre_file_sync/export_github_data.yml' ([#740](https://github.com/cds-snc/cds-superset/issues/740)) ([08a0ba8](https://github.com/cds-snc/cds-superset/commit/08a0ba878783d0e4bffbbc7cce0d450a3d6c9c14))
* upgrade `docker-scan` action ([#741](https://github.com/cds-snc/cds-superset/issues/741)) ([2520140](https://github.com/cds-snc/cds-superset/commit/2520140d229b3234db3f1dd6c9e55bed6731bc25))

## [3.24.1](https://github.com/cds-snc/cds-superset/compare/v3.24.0...v3.24.1) (2026-02-17)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#738](https://github.com/cds-snc/cds-superset/issues/738)) ([b1dd18c](https://github.com/cds-snc/cds-superset/commit/b1dd18c7071e79bcaf3748939a848f8aafe01f4e))
* **deps:** update all minor dependencies ([#737](https://github.com/cds-snc/cds-superset/issues/737)) ([4eb64c5](https://github.com/cds-snc/cds-superset/commit/4eb64c5c6914e6d901991044ff5aea8c400c56df))
* **deps:** update all non-major github action dependencies ([#735](https://github.com/cds-snc/cds-superset/issues/735)) ([3c1d920](https://github.com/cds-snc/cds-superset/commit/3c1d92067858412a30984ebe2c9e45cccd61e497))
* **deps:** update dependency authlib to v1.6.7 ([#736](https://github.com/cds-snc/cds-superset/issues/736)) ([9eb5d9f](https://github.com/cds-snc/cds-superset/commit/9eb5d9fe135b344131f30309aed0623fff9542cd))

## [3.24.0](https://github.com/cds-snc/cds-superset/compare/v3.23.0...v3.24.0) (2026-02-13)


### Features

* add `/.well-known/security.txt` response ([#734](https://github.com/cds-snc/cds-superset/issues/734)) ([4569d92](https://github.com/cds-snc/cds-superset/commit/4569d92d5b5be0545de7a029caec81a7a5554c96))
* enable Zitadel OAuth for Staging ([#732](https://github.com/cds-snc/cds-superset/issues/732)) ([3f85251](https://github.com/cds-snc/cds-superset/commit/3f85251a2c7c591d04cd242d5acf30f26d8a6926))

## [3.23.0](https://github.com/cds-snc/cds-superset/compare/v3.22.1...v3.23.0) (2026-02-09)


### Features

* add Zitadel OAuth support ([#727](https://github.com/cds-snc/cds-superset/issues/727)) ([3f1d2ba](https://github.com/cds-snc/cds-superset/commit/3f1d2ba43ae571207989816e51e5b513f0f3eaec))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#730](https://github.com/cds-snc/cds-superset/issues/730)) ([a7fb24b](https://github.com/cds-snc/cds-superset/commit/a7fb24b08d290df0adba7cc031f621b8f5e60ace))
* **deps:** update all minor dependencies ([#729](https://github.com/cds-snc/cds-superset/issues/729)) ([beb8927](https://github.com/cds-snc/cds-superset/commit/beb892736d2c0766822b6157e12e0bd39b2b2520))
* **deps:** update all non-major github action dependencies ([#728](https://github.com/cds-snc/cds-superset/issues/728)) ([b614e42](https://github.com/cds-snc/cds-superset/commit/b614e423969e9a73b55618a4bf7b50be698575ad))

## [3.22.1](https://github.com/cds-snc/cds-superset/compare/v3.22.0...v3.22.1) (2026-02-05)


### Miscellaneous Chores

* sync Terrafrom with updated database settings ([#724](https://github.com/cds-snc/cds-superset/issues/724)) ([ecbb2c0](https://github.com/cds-snc/cds-superset/commit/ecbb2c09b81800249a7f7e013f1a95652543bed9))

## [3.22.0](https://github.com/cds-snc/cds-superset/compare/v3.21.1...v3.22.0) (2026-02-04)


### Features

* update PG parameter group to support replication ([#721](https://github.com/cds-snc/cds-superset/issues/721)) ([660d315](https://github.com/cds-snc/cds-superset/commit/660d3154d9b9ded65a46476446a1b08358609998))


### Bug Fixes

* adjust max_worker_processes ([#723](https://github.com/cds-snc/cds-superset/issues/723)) ([48831a9](https://github.com/cds-snc/cds-superset/commit/48831a9adcec6794fe4f0113c26885d7f440703c))
* revert parameter group desc name change ([#722](https://github.com/cds-snc/cds-superset/issues/722)) ([ea9487e](https://github.com/cds-snc/cds-superset/commit/ea9487e8130ce430573f186f70348a44eb5228f5))


### Miscellaneous Chores

* remove RDS proxy ([#710](https://github.com/cds-snc/cds-superset/issues/710)) ([dc03535](https://github.com/cds-snc/cds-superset/commit/dc0353529c3a718e58d018b177af9d03ebc87d9c))

## [3.21.1](https://github.com/cds-snc/cds-superset/compare/v3.21.0...v3.21.1) (2026-02-04)


### Miscellaneous Chores

* tune ECS task CPU/memory resources ([#718](https://github.com/cds-snc/cds-superset/issues/718)) ([52d608e](https://github.com/cds-snc/cds-superset/commit/52d608e3827f73939ce9d552d976a0feae0e1bec))

## [3.21.0](https://github.com/cds-snc/cds-superset/compare/v3.20.1...v3.21.0) (2026-02-02)


### Features

* shutdown Staging overnight ([#698](https://github.com/cds-snc/cds-superset/issues/698)) ([bfddeb0](https://github.com/cds-snc/cds-superset/commit/bfddeb0464d82f2cb0f829438940838bc6dab45c))
* test access workflow ([#699](https://github.com/cds-snc/cds-superset/issues/699)) ([89459b0](https://github.com/cds-snc/cds-superset/commit/89459b074b0f53c0b8d73265a301385b73891f5d))


### Bug Fixes

* add missing parameter ([#717](https://github.com/cds-snc/cds-superset/issues/717)) ([e9b0181](https://github.com/cds-snc/cds-superset/commit/e9b01816db22b213b4807e5a1e61a403d1e3713f))
* alert when the `Test access denied` workflow fails ([#709](https://github.com/cds-snc/cds-superset/issues/709)) ([e8d5394](https://github.com/cds-snc/cds-superset/commit/e8d5394a10f9fb64f12239c5fc91f4ff1fa9f69a))
* remove package upgrade ([#701](https://github.com/cds-snc/cds-superset/issues/701)) ([423094f](https://github.com/cds-snc/cds-superset/commit/423094f88f4bd58387bb1b09f148cc9c4736287e))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#716](https://github.com/cds-snc/cds-superset/issues/716)) ([624797c](https://github.com/cds-snc/cds-superset/commit/624797c16532233e331abf175bd21765d3dbdd8b))
* **deps:** update actions/checkout action to v6 ([#703](https://github.com/cds-snc/cds-superset/issues/703)) ([336b928](https://github.com/cds-snc/cds-superset/commit/336b9281fbadca093fe8279e351f13dd0db68fef))
* **deps:** update actions/setup-python action to v6 ([#704](https://github.com/cds-snc/cds-superset/issues/704)) ([6ae66f1](https://github.com/cds-snc/cds-superset/commit/6ae66f1ec593bb9590d896b9430d6ed62e0bc5e3))
* **deps:** update cds-snc/terraform-plan action to v4 ([#705](https://github.com/cds-snc/cds-superset/issues/705)) ([0c433f8](https://github.com/cds-snc/cds-superset/commit/0c433f8b851477c9b6712d4665d9e44a064daac4))
* **deps:** update dependency black to v26 ([#706](https://github.com/cds-snc/cds-superset/issues/706)) ([e5b676f](https://github.com/cds-snc/cds-superset/commit/e5b676fbca657d8ef61e87e308dceecef79f1f21))
* **deps:** update dependency gunicorn to v24 ([#707](https://github.com/cds-snc/cds-superset/issues/707)) ([c5f6020](https://github.com/cds-snc/cds-superset/commit/c5f60206a09b61a9eb3599604f3bfb95c0188226))
* **deps:** update dependency prophet to v1.2.2 ([#714](https://github.com/cds-snc/cds-superset/issues/714)) ([5903866](https://github.com/cds-snc/cds-superset/commit/5903866d15e5294b25c069f444f14a87c9189a21))
* **deps:** update github/codeql-action action to v4.31.11 ([#712](https://github.com/cds-snc/cds-superset/issues/712)) ([d2952fb](https://github.com/cds-snc/cds-superset/commit/d2952fb847627dd7735ca6dbe53a26ad91846929))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to fb17cc9 ([#711](https://github.com/cds-snc/cds-superset/issues/711)) ([e32683d](https://github.com/cds-snc/cds-superset/commit/e32683d8490c93e0b0024338de937a4c59fefa3f))
* run shutdown between 11pm-11am UTC ([#702](https://github.com/cds-snc/cds-superset/issues/702)) ([fbad999](https://github.com/cds-snc/cds-superset/commit/fbad99942dbe1804aa625890de427af716ae5b6f))
* switch to RDS cluster endpoint ([#715](https://github.com/cds-snc/cds-superset/issues/715)) ([6985e70](https://github.com/cds-snc/cds-superset/commit/6985e70815c8c503ae326c1e32683b0d26dfb8c4))

## [3.20.1](https://github.com/cds-snc/cds-superset/compare/v3.20.0...v3.20.1) (2026-01-27)


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#695](https://github.com/cds-snc/cds-superset/issues/695)) ([98e5ae5](https://github.com/cds-snc/cds-superset/commit/98e5ae535b661a4cc553f6c79482a41eb844edc9))
* **deps:** update dependency pyathena to v3.25.0 ([#696](https://github.com/cds-snc/cds-superset/issues/696)) ([664cae1](https://github.com/cds-snc/cds-superset/commit/664cae15799a03d83b366a29e4f4261d5b9c645d))

## [3.20.0](https://github.com/cds-snc/cds-superset/compare/v3.19.1...v3.20.0) (2026-01-22)


### Features

* add raw bucket read permission for qualtrics ([#693](https://github.com/cds-snc/cds-superset/issues/693)) ([2abc8fd](https://github.com/cds-snc/cds-superset/commit/2abc8fdb849e1019f8f89af8c079fcd7904f4241))

## [3.19.1](https://github.com/cds-snc/cds-superset/compare/v3.19.0...v3.19.1) (2026-01-21)


### Bug Fixes

* add the ecpg binary ([#689](https://github.com/cds-snc/cds-superset/issues/689)) ([c097948](https://github.com/cds-snc/cds-superset/commit/c097948320b1c8e413058606d21f6bc81e13815e))
* path triggers for Terraform static scan ([#691](https://github.com/cds-snc/cds-superset/issues/691)) ([32d3891](https://github.com/cds-snc/cds-superset/commit/32d3891d94204d1f9d328f8286e14fc2bb5dedf5))
* send VPC flow logs to Cloud Based Sensor ([#692](https://github.com/cds-snc/cds-superset/issues/692)) ([3a68958](https://github.com/cds-snc/cds-superset/commit/3a689582e90aefe360e63dce67070d81a46051ea))


### Miscellaneous Chores

* synced local '.github/workflows/backstage-catalog-helper.yml' with remote 'tools/sre_file_sync/backstage-catalog-helper.yml' ([#688](https://github.com/cds-snc/cds-superset/issues/688)) ([3d4f1be](https://github.com/cds-snc/cds-superset/commit/3d4f1be55983af942980382f2a0f5ebdb1406ade))

## [3.19.0](https://github.com/cds-snc/cds-superset/compare/v3.18.0...v3.19.0) (2026-01-20)


### Features

* add qualtrics data ([#686](https://github.com/cds-snc/cds-superset/issues/686)) ([d4833f7](https://github.com/cds-snc/cds-superset/commit/d4833f76670d43e062196a103e1868dd78c483ec))

## [3.18.0](https://github.com/cds-snc/cds-superset/compare/v3.17.0...v3.18.0) (2026-01-19)


### Features

* manage dashboard cache warmup tags ([#680](https://github.com/cds-snc/cds-superset/issues/680)) ([5c87300](https://github.com/cds-snc/cds-superset/commit/5c873009680bae5988a9a1bfd978c78816c2bcb9))


### Bug Fixes

* add bypass header for the firewall's Canada-only geolocation rule ([#682](https://github.com/cds-snc/cds-superset/issues/682)) ([aeea3d5](https://github.com/cds-snc/cds-superset/commit/aeea3d5c8b1064ea6f200dac57ed8236dce71cc7))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#685](https://github.com/cds-snc/cds-superset/issues/685)) ([9fc5204](https://github.com/cds-snc/cds-superset/commit/9fc5204fe626b850009633adde19f43740dc0451))
* **deps:** update all non-major github action dependencies ([#684](https://github.com/cds-snc/cds-superset/issues/684)) ([8046127](https://github.com/cds-snc/cds-superset/commit/8046127802439ee860faf4233a813e0a072f82dd))
* **deps:** update dependency pyathena to v3.24.1 ([#683](https://github.com/cds-snc/cds-superset/issues/683)) ([6beda7d](https://github.com/cds-snc/cds-superset/commit/6beda7db82800fc367c51bc66934ef5fd9aa2ea9))

## [3.17.0](https://github.com/cds-snc/cds-superset/compare/v3.16.0...v3.17.0) (2026-01-15)


### Features

* enable tagging system and cache warmup based on tags ([#679](https://github.com/cds-snc/cds-superset/issues/679)) ([486b7ad](https://github.com/cds-snc/cds-superset/commit/486b7ad30c371caeee2f04786e7462cb6943ca2b))


### Bug Fixes

* remove unnecessary dependencies ([#676](https://github.com/cds-snc/cds-superset/issues/676)) ([b9ad38f](https://github.com/cds-snc/cds-superset/commit/b9ad38fc6f86c4fc3147535a17508a703aa68ee5))

## [3.16.0](https://github.com/cds-snc/cds-superset/compare/v3.15.2...v3.16.0) (2026-01-15)


### Features

* add CloudWatch alarms for long running queries ([#677](https://github.com/cds-snc/cds-superset/issues/677)) ([e2c9290](https://github.com/cds-snc/cds-superset/commit/e2c92909c5512d53634cd121ae2da9e81c6ed83e))


### Bug Fixes

* increase database pool size ([#674](https://github.com/cds-snc/cds-superset/issues/674)) ([ff84393](https://github.com/cds-snc/cds-superset/commit/ff843930ad21fe74a96debd868085b7f4c97262f))

## [3.15.2](https://github.com/cds-snc/cds-superset/compare/v3.15.1...v3.15.2) (2026-01-12)


### Bug Fixes

* CDS log and system use notification ([#666](https://github.com/cds-snc/cds-superset/issues/666)) ([5f56b5f](https://github.com/cds-snc/cds-superset/commit/5f56b5f8f7e3425fcc0acc8edaf2ff901b72503b))
* dark mode system use notification ([#667](https://github.com/cds-snc/cds-superset/issues/667)) ([bcf5820](https://github.com/cds-snc/cds-superset/commit/bcf582045026452a1741cc543b047ee92cf9945b))
* only display system use on login page ([#668](https://github.com/cds-snc/cds-superset/issues/668)) ([32844eb](https://github.com/cds-snc/cds-superset/commit/32844ebf07a644dc949c935dd6c2b50d7a6c94f5))
* remove risk of code injection ([#669](https://github.com/cds-snc/cds-superset/issues/669)) ([787e14c](https://github.com/cds-snc/cds-superset/commit/787e14c571801abeba54582cfddf18cc2dbb60b9))
* suppress `unsupported` errors as well ([#670](https://github.com/cds-snc/cds-superset/issues/670)) ([dc4e5ca](https://github.com/cds-snc/cds-superset/commit/dc4e5cabe0b6a6c1af2922778e751f1f858ff1bf))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#673](https://github.com/cds-snc/cds-superset/issues/673)) ([571f520](https://github.com/cds-snc/cds-superset/commit/571f5203e4538d29c74e70993f69b41467e852b6))
* **deps:** update cds-snc/dns-proxy-action digest to b9ffe8d ([#671](https://github.com/cds-snc/cds-superset/issues/671)) ([4d3b151](https://github.com/cds-snc/cds-superset/commit/4d3b151c8ed92e0775ad4aaab23d5c571c07c2b5))
* **deps:** update dependency pyathena to v3.24.0 ([#672](https://github.com/cds-snc/cds-superset/issues/672)) ([b5adf26](https://github.com/cds-snc/cds-superset/commit/b5adf26a1f346fa6b506ae3b2fb0be33034324e7))
* update to v6 ([#664](https://github.com/cds-snc/cds-superset/issues/664)) ([cd5ff76](https://github.com/cds-snc/cds-superset/commit/cd5ff76646d6589fcfa9623f925c4bfcc2a5ba51))

## [3.15.1](https://github.com/cds-snc/cds-superset/compare/v3.15.0...v3.15.1) (2026-01-05)


### Bug Fixes

* Dependabot alert fixes ([#662](https://github.com/cds-snc/cds-superset/issues/662)) ([b52eb36](https://github.com/cds-snc/cds-superset/commit/b52eb3612a941b10c86bb3a14d709fec2dc55afb))
* use FARGATE_SPOT in Staging ([#663](https://github.com/cds-snc/cds-superset/issues/663)) ([c9d2b45](https://github.com/cds-snc/cds-superset/commit/c9d2b453b3078e083397cc0faff345906168799f))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#658](https://github.com/cds-snc/cds-superset/issues/658)) ([740c6b9](https://github.com/cds-snc/cds-superset/commit/740c6b98d8f1313243704d1de37a209ce812cf78))
* **deps:** update all non-major github action dependencies ([#660](https://github.com/cds-snc/cds-superset/issues/660)) ([0a8ac68](https://github.com/cds-snc/cds-superset/commit/0a8ac683f3e3ba93f17e7c0e7d1e6218bff46855))
* **deps:** update dependency authlib to v1.6.6 ([#655](https://github.com/cds-snc/cds-superset/issues/655)) ([2e4e6b6](https://github.com/cds-snc/cds-superset/commit/2e4e6b6af326dfcaada846c2580c0f5a6473bace))
* **deps:** update github/codeql-action action to v4.31.8 ([#656](https://github.com/cds-snc/cds-superset/issues/656)) ([fe65723](https://github.com/cds-snc/cds-superset/commit/fe6572314e20d9499eccd13b11380054dbbc2332))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 03e618a ([#654](https://github.com/cds-snc/cds-superset/issues/654)) ([ffa4f5c](https://github.com/cds-snc/cds-superset/commit/ffa4f5c2d788595e9bfdac1fe9f295421e6d97b2))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.10.1 ([#657](https://github.com/cds-snc/cds-superset/issues/657)) ([e9f6178](https://github.com/cds-snc/cds-superset/commit/e9f61784ff94c56f503787643b3e99d63a85b255))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.10.2 ([#661](https://github.com/cds-snc/cds-superset/issues/661)) ([15ac485](https://github.com/cds-snc/cds-superset/commit/15ac48590fd27968c7ed364a81ebdc13db2b5636))

## [3.15.0](https://github.com/cds-snc/cds-superset/compare/v3.14.3...v3.15.0) (2025-12-18)


### Features

* add GA tables ([#652](https://github.com/cds-snc/cds-superset/issues/652)) ([0951a62](https://github.com/cds-snc/cds-superset/commit/0951a6287f5e8ed6df0ec1cbb33ab0ab319907b9))

## [3.14.3](https://github.com/cds-snc/cds-superset/compare/v3.14.2...v3.14.3) (2025-12-16)


### Bug Fixes

* bump to layer version with Python 3.13 support ([#651](https://github.com/cds-snc/cds-superset/issues/651)) ([2c98c88](https://github.com/cds-snc/cds-superset/commit/2c98c885319d346e2a80951f26d7c67bf94feda6))


### Miscellaneous Chores

* upgrade sentinel_forwarder to latest release ([#649](https://github.com/cds-snc/cds-superset/issues/649)) ([3c5cf62](https://github.com/cds-snc/cds-superset/commit/3c5cf6272019203634676279ad3fbb9ec0067516))

## [3.14.2](https://github.com/cds-snc/cds-superset/compare/v3.14.1...v3.14.2) (2025-12-15)


### Bug Fixes

* set localhost as a CSP frame-ancestor for debug envs ([#645](https://github.com/cds-snc/cds-superset/issues/645)) ([3fc05a1](https://github.com/cds-snc/cds-superset/commit/3fc05a1173e67654db5d9954e2a2fbbb8a4218d3))
* update how ECS task definition is retrieved ([#643](https://github.com/cds-snc/cds-superset/issues/643)) ([988911f](https://github.com/cds-snc/cds-superset/commit/988911ffc4c4fd74627eaf0e5bd921705ad63d8b))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#647](https://github.com/cds-snc/cds-superset/issues/647)) ([3a2caf3](https://github.com/cds-snc/cds-superset/commit/3a2caf3329de6d3ce0f22ffbb625ab5f9b1f68c5))
* **deps:** update all non-major github action dependencies ([#644](https://github.com/cds-snc/cds-superset/issues/644)) ([f378833](https://github.com/cds-snc/cds-superset/commit/f378833b95de5a8963ecf8c04f75acb5d6033e17))
* **deps:** update dependency black to v25.12.0 ([#646](https://github.com/cds-snc/cds-superset/issues/646)) ([07b1492](https://github.com/cds-snc/cds-superset/commit/07b1492a8fd5f16bcf729dd483fc850fa62a57d2))

## [3.14.1](https://github.com/cds-snc/cds-superset/compare/v3.14.0...v3.14.1) (2025-12-12)


### Bug Fixes

* add new JWT token secret to workflow ([#637](https://github.com/cds-snc/cds-superset/issues/637)) ([dbe30e1](https://github.com/cds-snc/cds-superset/commit/dbe30e1965e9329a61c61c0816caed4b0cd1149c))
* Content Security Policy configs ([#640](https://github.com/cds-snc/cds-superset/issues/640)) ([ce4b5bd](https://github.com/cds-snc/cds-superset/commit/ce4b5bd5f3781d22ff4599db195b97e297a4b199))
* error alarm pattern and suppress OpenTelemetry errors ([#641](https://github.com/cds-snc/cds-superset/issues/641)) ([e19f126](https://github.com/cds-snc/cds-superset/commit/e19f126e161aa272b985323f272c16c44c184c82))
* track the deployed ECS task's deployed image ([#642](https://github.com/cds-snc/cds-superset/issues/642)) ([7d17bc8](https://github.com/cds-snc/cds-superset/commit/7d17bc8f8f02ef0a529b5ef3c3e46c30881832c8))
* update Superset's default Content Security Policy ([#639](https://github.com/cds-snc/cds-superset/issues/639)) ([bf6e4a6](https://github.com/cds-snc/cds-superset/commit/bf6e4a6f59a0772630621522a456143805f5e628))

## [3.14.0](https://github.com/cds-snc/cds-superset/compare/v3.13.1...v3.14.0) (2025-12-08)


### Features

* Superset embedded dashboard config ([#633](https://github.com/cds-snc/cds-superset/issues/633)) ([3fd30fd](https://github.com/cds-snc/cds-superset/commit/3fd30fd8813a69142a4ed1a2505354f526fcca8d))


### Bug Fixes

* surpress unactionable user caused alarms ([#632](https://github.com/cds-snc/cds-superset/issues/632)) ([379b72a](https://github.com/cds-snc/cds-superset/commit/379b72ae58a5793c19ad30a19c95dd28fb200138))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#636](https://github.com/cds-snc/cds-superset/issues/636)) ([afc77db](https://github.com/cds-snc/cds-superset/commit/afc77dbce58fccc18a155baa87037e73633183e7))
* **deps:** update all non-major github action dependencies ([#635](https://github.com/cds-snc/cds-superset/issues/635)) ([d22dd93](https://github.com/cds-snc/cds-superset/commit/d22dd93e9594e536f4fac3dcf68daa96af09cd0f))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 7916038 ([#627](https://github.com/cds-snc/cds-superset/issues/627)) ([50ea849](https://github.com/cds-snc/cds-superset/commit/50ea849216836a79948e2bf2aaf23c0161bec3be))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.9.1 ([#634](https://github.com/cds-snc/cds-superset/issues/634)) ([54bf477](https://github.com/cds-snc/cds-superset/commit/54bf477c1a4475155ffb261a7c065aa6934839ba))
* remove default Renovate config ([#631](https://github.com/cds-snc/cds-superset/issues/631)) ([fb57b00](https://github.com/cds-snc/cds-superset/commit/fb57b00289a4e98b4f9e3cfdba46f8eff3d90f5b))

## [3.13.1](https://github.com/cds-snc/cds-superset/compare/v3.13.0...v3.13.1) (2025-12-01)


### Miscellaneous Chores

* **deps:** update all minor dependencies ([#628](https://github.com/cds-snc/cds-superset/issues/628)) ([1dd3485](https://github.com/cds-snc/cds-superset/commit/1dd348529043165c60cdc79d7e60ac5e240ea37d))
* **deps:** update all non-major github action dependencies ([#629](https://github.com/cds-snc/cds-superset/issues/629)) ([e85ec8f](https://github.com/cds-snc/cds-superset/commit/e85ec8ff825e401c8c40ad9551c79355392a3c20))
* enable Renovate OSV and GitHub vulnerability alert PRs ([#626](https://github.com/cds-snc/cds-superset/issues/626)) ([48e71b2](https://github.com/cds-snc/cds-superset/commit/48e71b28d27972f8a43671a54e2e60ca97767864))
* synced local '.github/workflows/export_github_data.yml' with remote 'tools/sre_file_sync/export_github_data.yml' ([#624](https://github.com/cds-snc/cds-superset/issues/624)) ([f264bcd](https://github.com/cds-snc/cds-superset/commit/f264bcd63f3d4d6ec3ea7dbd305f9d5947317986))

## [3.13.0](https://github.com/cds-snc/cds-superset/compare/v3.12.0...v3.13.0) (2025-11-24)


### Features

* setup OpenTelemetry instrumentation ([#617](https://github.com/cds-snc/cds-superset/issues/617)) ([99927b4](https://github.com/cds-snc/cds-superset/commit/99927b463e8cd5ddeac68e9158cd2877bc3015d4))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#621](https://github.com/cds-snc/cds-superset/issues/621)) ([6cce7c6](https://github.com/cds-snc/cds-superset/commit/6cce7c605d762fba0f68bea463f0295c02a16cb9))
* **deps:** update all non-major github action dependencies ([#619](https://github.com/cds-snc/cds-superset/issues/619)) ([972a075](https://github.com/cds-snc/cds-superset/commit/972a0758235e51e3f4e4fc7bcddeac1707287cc4))
* **deps:** update dependency pyathena to v3.21.1 ([#620](https://github.com/cds-snc/cds-superset/issues/620)) ([3689e5f](https://github.com/cds-snc/cds-superset/commit/3689e5f7027e295e484d0d588a3419c5e08fc057))
* suppress OpenTelementry export errors during task restart ([#623](https://github.com/cds-snc/cds-superset/issues/623)) ([b889494](https://github.com/cds-snc/cds-superset/commit/b889494e502e3e435a5796b25fac62c03ae624a7))

## [3.12.0](https://github.com/cds-snc/cds-superset/compare/v3.11.1...v3.12.0) (2025-11-17)


### Features

* add secret scanning to TF plan ([#607](https://github.com/cds-snc/cds-superset/issues/607)) ([25b1c76](https://github.com/cds-snc/cds-superset/commit/25b1c765099bc27c1c6da2d85624a7f5a694b901))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#611](https://github.com/cds-snc/cds-superset/issues/611)) ([1d21574](https://github.com/cds-snc/cds-superset/commit/1d21574e217e2bc007c637aaedde257c36207c31))
* **deps:** lock file maintenance ([#616](https://github.com/cds-snc/cds-superset/issues/616)) ([76c6304](https://github.com/cds-snc/cds-superset/commit/76c6304a742280e57bcd2ee88d7865a8b6a6741a))
* **deps:** update all minor dependencies ([#615](https://github.com/cds-snc/cds-superset/issues/615)) ([2cd6c3f](https://github.com/cds-snc/cds-superset/commit/2cd6c3fa80b55cf1ca690887d99ce7ee8c0dd249))
* **deps:** update all non-major github action dependencies ([#609](https://github.com/cds-snc/cds-superset/issues/609)) ([0d85d3c](https://github.com/cds-snc/cds-superset/commit/0d85d3ce9581ccec256f19a957d7fe6ef0d9b46e))
* **deps:** update docker/setup-qemu-action action to v3.7.0 ([#614](https://github.com/cds-snc/cds-superset/issues/614)) ([98707ed](https://github.com/cds-snc/cds-superset/commit/98707ed898654224aa1e9b40b0c6f0bc9570c537))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.8.4 ([#610](https://github.com/cds-snc/cds-superset/issues/610)) ([b9e2ae3](https://github.com/cds-snc/cds-superset/commit/b9e2ae3c65fe4cd0526a6bbdf5a4e8068565e969))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.8.6 ([#613](https://github.com/cds-snc/cds-superset/issues/613)) ([69e2eb9](https://github.com/cds-snc/cds-superset/commit/69e2eb9837a473b261d5abfb12a3a826e700af48))
* test new IAM S3 backup role ([#612](https://github.com/cds-snc/cds-superset/issues/612)) ([34bb549](https://github.com/cds-snc/cds-superset/commit/34bb5497f78a7011030acb0a72f8ece5e304de20))

## [3.11.1](https://github.com/cds-snc/cds-superset/compare/v3.11.0...v3.11.1) (2025-11-03)


### Bug Fixes

* workflow failure Slack message ([#606](https://github.com/cds-snc/cds-superset/issues/606)) ([0291d44](https://github.com/cds-snc/cds-superset/commit/0291d4478d273f45e9260a7f715a0be137af02a6))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#604](https://github.com/cds-snc/cds-superset/issues/604)) ([06d7fea](https://github.com/cds-snc/cds-superset/commit/06d7fea6b955e20e2d99e220abb77f11ae116840))
* **deps:** update all non-major github action dependencies ([#603](https://github.com/cds-snc/cds-superset/issues/603)) ([d625324](https://github.com/cds-snc/cds-superset/commit/d6253243932723b0444792c7d28bd5d66265f037))
* **deps:** update all patch dependencies ([#602](https://github.com/cds-snc/cds-superset/issues/602)) ([150b3a2](https://github.com/cds-snc/cds-superset/commit/150b3a20a8ed19b889ceddf970431ede40a78c31))

## [3.11.0](https://github.com/cds-snc/cds-superset/compare/v3.10.0...v3.11.0) (2025-10-31)


### Features

* add `ManageUserRoles` role ([#600](https://github.com/cds-snc/cds-superset/issues/600)) ([603a4ac](https://github.com/cds-snc/cds-superset/commit/603a4ac7fa1fb23168e18513ef255698f7393893))

## [3.10.0](https://github.com/cds-snc/cds-superset/compare/v3.9.0...v3.10.0) (2025-10-30)


### Features

* enable Flask App Builder security API endpoints ([#597](https://github.com/cds-snc/cds-superset/issues/597)) ([7c00836](https://github.com/cds-snc/cds-superset/commit/7c008367086da51d931f6225a06a2ddc2bb7c0aa))


### Bug Fixes

* database integration test physical tables only ([#599](https://github.com/cds-snc/cds-superset/issues/599)) ([f97f53c](https://github.com/cds-snc/cds-superset/commit/f97f53c068d8eedea4ab77382f5185164b0db605))

## [3.9.0](https://github.com/cds-snc/cds-superset/compare/v3.8.3...v3.9.0) (2025-10-27)


### Features

* allow `ReadOnly` role to schedule email reports ([#592](https://github.com/cds-snc/cds-superset/issues/592)) ([5a042c0](https://github.com/cds-snc/cds-superset/commit/5a042c0351efa4b1523eb2edddbfe7724a6aa692))


### Bug Fixes

* add Manage menu access to `ReadOnly` ([#593](https://github.com/cds-snc/cds-superset/issues/593)) ([fb46f42](https://github.com/cds-snc/cds-superset/commit/fb46f4237a1d3f95202899251433e7200930e155))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#596](https://github.com/cds-snc/cds-superset/issues/596)) ([3739d2e](https://github.com/cds-snc/cds-superset/commit/3739d2e0dea87505516bf0a5334b3eb368860e27))
* **deps:** update all minor dependencies ([#595](https://github.com/cds-snc/cds-superset/issues/595)) ([0cc4c17](https://github.com/cds-snc/cds-superset/commit/0cc4c1726165621d3185f62454d6e1a557d436f5))
* **deps:** update aws-actions/amazon-ecs-render-task-definition action to v1.8.1 ([#594](https://github.com/cds-snc/cds-superset/issues/594)) ([3010964](https://github.com/cds-snc/cds-superset/commit/30109641df50cb9d9d0fe458e8887b285fa97375))
* synced local '.github/workflows/export_github_data.yml' with remote 'tools/sre_file_sync/export_github_data.yml' ([#590](https://github.com/cds-snc/cds-superset/issues/590)) ([51a0991](https://github.com/cds-snc/cds-superset/commit/51a09917ec692b3def67d29a0ab1d4eaa9b706ad))

## [3.8.3](https://github.com/cds-snc/cds-superset/compare/v3.8.2...v3.8.3) (2025-10-20)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#588](https://github.com/cds-snc/cds-superset/issues/588)) ([454631c](https://github.com/cds-snc/cds-superset/commit/454631cde0bff3d40119754153cfa09cd4bf0cc5))
* **deps:** update actions/dependency-review-action action to v4.8.1 ([#585](https://github.com/cds-snc/cds-superset/issues/585)) ([94c84e3](https://github.com/cds-snc/cds-superset/commit/94c84e3160765dc7c6848812a547fdc23a460163))
* **deps:** update all patch dependencies ([#586](https://github.com/cds-snc/cds-superset/issues/586)) ([e9d1cc2](https://github.com/cds-snc/cds-superset/commit/e9d1cc2aec16f5a79844d5a7d9e1313f04476b61))
* **deps:** update dependency python to v3.14.0 ([#587](https://github.com/cds-snc/cds-superset/issues/587)) ([b4682b4](https://github.com/cds-snc/cds-superset/commit/b4682b40b16a949eff3fdaa0b2bdf5eb5f8e078b))
* **deps:** update github/codeql-action action to v4 ([#583](https://github.com/cds-snc/cds-superset/issues/583)) ([6432f2b](https://github.com/cds-snc/cds-superset/commit/6432f2b9e0a83f4be67bdccf6957bdb86500af5c))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 1f1835d ([#584](https://github.com/cds-snc/cds-superset/issues/584)) ([3e9fe5f](https://github.com/cds-snc/cds-superset/commit/3e9fe5f0b9b759dd01b6237e8ecc3eeb678c3e86))

## [3.8.2](https://github.com/cds-snc/cds-superset/compare/v3.8.1...v3.8.2) (2025-10-14)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#581](https://github.com/cds-snc/cds-superset/issues/581)) ([7521761](https://github.com/cds-snc/cds-superset/commit/7521761b9fc9284c681d4effa25311e0e922c6b8))
* **deps:** update all non-major github action dependencies ([#580](https://github.com/cds-snc/cds-superset/issues/580)) ([0b3b07e](https://github.com/cds-snc/cds-superset/commit/0b3b07e8aebd8f6980703d6f9231e2bd1d96d485))
* **deps:** update dependency authlib to v1.6.5 [security] ([#579](https://github.com/cds-snc/cds-superset/issues/579)) ([57c43e4](https://github.com/cds-snc/cds-superset/commit/57c43e436a8397983073fcff2f9f478da3432f2a))

## [3.8.1](https://github.com/cds-snc/cds-superset/compare/v3.8.0...v3.8.1) (2025-10-08)


### Bug Fixes

* adjust alarms and suppress fetch_url errors ([#577](https://github.com/cds-snc/cds-superset/issues/577)) ([a0a66fe](https://github.com/cds-snc/cds-superset/commit/a0a66fe073a020d8370154de20790a3ff87c3dfe))

## [3.8.0](https://github.com/cds-snc/cds-superset/compare/v3.7.1...v3.8.0) (2025-10-07)


### Features

* add github metadata tables ([#576](https://github.com/cds-snc/cds-superset/issues/576)) ([fde62ce](https://github.com/cds-snc/cds-superset/commit/fde62ce6c74cca36a16d4fd68b9db30aed45b802))


### Miscellaneous Chores

* **deps:** update aws-actions/configure-aws-credentials action to v5 ([#573](https://github.com/cds-snc/cds-superset/issues/573)) ([e624311](https://github.com/cds-snc/cds-superset/commit/e624311c822660f06d1d3b0c97c2f794a806257c))
* synced local '.github/workflows/export_github_data.yml' with remote 'tools/sre_file_sync/export_github_data.yml' ([#575](https://github.com/cds-snc/cds-superset/issues/575)) ([048f9c5](https://github.com/cds-snc/cds-superset/commit/048f9c5122f2400e0e7c1a5bd07c9d4f1aefd515))

## [3.7.1](https://github.com/cds-snc/cds-superset/compare/v3.7.0...v3.7.1) (2025-10-07)


### Bug Fixes

* adjust alarm filter patterns ([#571](https://github.com/cds-snc/cds-superset/issues/571)) ([d8b871c](https://github.com/cds-snc/cds-superset/commit/d8b871ceaedf725c0b7fd36880b0ef64cb8031ff))

## [3.7.0](https://github.com/cds-snc/cds-superset/compare/v3.6.0...v3.7.0) (2025-10-06)


### Features

* add custom colors ([#566](https://github.com/cds-snc/cds-superset/issues/566)) ([a6773d6](https://github.com/cds-snc/cds-superset/commit/a6773d696f1eee035b2beae13b7360f83ace6b66))


### Bug Fixes

* sync Terraform with RDS version ([#570](https://github.com/cds-snc/cds-superset/issues/570)) ([5f51916](https://github.com/cds-snc/cds-superset/commit/5f519163c80b35e6e76496fe335005ea78585218))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#569](https://github.com/cds-snc/cds-superset/issues/569)) ([2de8eab](https://github.com/cds-snc/cds-superset/commit/2de8eab5a12c21424621e6ecfc3b09085be8eb75))
* **deps:** update all non-major github action dependencies ([#568](https://github.com/cds-snc/cds-superset/issues/568)) ([9fa08db](https://github.com/cds-snc/cds-superset/commit/9fa08db22fe24ee662d11806beac2c9f3dd979a5))
* synced file(s) with cds-snc/site-reliability-engineering ([#560](https://github.com/cds-snc/cds-superset/issues/560)) ([0f87e92](https://github.com/cds-snc/cds-superset/commit/0f87e92202ec245f9c2856d7caed4e22ec8b8900))

## [3.6.0](https://github.com/cds-snc/cds-superset/compare/v3.5.4...v3.6.0) (2025-10-02)


### Features

* export gh metadata to s3 ([#565](https://github.com/cds-snc/cds-superset/issues/565)) ([346d6d0](https://github.com/cds-snc/cds-superset/commit/346d6d0dc697ae61d53be2a8f7d342b717c37cce))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#563](https://github.com/cds-snc/cds-superset/issues/563)) ([63f5684](https://github.com/cds-snc/cds-superset/commit/63f5684cad7dee4a4d44d29aa4c1d49b5e2feb05))
* **deps:** update all minor dependencies ([#562](https://github.com/cds-snc/cds-superset/issues/562)) ([19c127f](https://github.com/cds-snc/cds-superset/commit/19c127f8ecc4ca176519750f556fc157f2088ef5))

## [3.5.4](https://github.com/cds-snc/cds-superset/compare/v3.5.3...v3.5.4) (2025-09-23)


### Bug Fixes

* add workflow security fixes ([#555](https://github.com/cds-snc/cds-superset/issues/555)) ([8cc6899](https://github.com/cds-snc/cds-superset/commit/8cc68995b62a25c824ebc28c548ad44da23db8cd))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#558](https://github.com/cds-snc/cds-superset/issues/558)) ([5df86b9](https://github.com/cds-snc/cds-superset/commit/5df86b967d4991dda25ef2efee2bb47323f665c8))
* **deps:** update all non-major github action dependencies ([#556](https://github.com/cds-snc/cds-superset/issues/556)) ([a99c672](https://github.com/cds-snc/cds-superset/commit/a99c672e6009e4526700dec5218633148b4a34e9))
* **deps:** update dependency authlib to v1.6.4 [security] ([#561](https://github.com/cds-snc/cds-superset/issues/561)) ([0d701b2](https://github.com/cds-snc/cds-superset/commit/0d701b2a0001dd143a9f759a12daa2a795ce9099))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.7.1 ([#557](https://github.com/cds-snc/cds-superset/issues/557)) ([fce09d1](https://github.com/cds-snc/cds-superset/commit/fce09d13bf5a244e1876175ddf7b6ac24bb0c339))

## [3.5.3](https://github.com/cds-snc/cds-superset/compare/v3.5.2...v3.5.3) (2025-09-15)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#553](https://github.com/cds-snc/cds-superset/issues/553)) ([f2d13ea](https://github.com/cds-snc/cds-superset/commit/f2d13ea8f5f5486eba77b99a0b5d5feacc001c28))
* **deps:** update all non-major github action dependencies ([#551](https://github.com/cds-snc/cds-superset/issues/551)) ([ae98d8b](https://github.com/cds-snc/cds-superset/commit/ae98d8bc388b6d9667874a7ae870210b40021482))
* **deps:** update apache/superset:5.0.0 docker digest to 09735ad ([#550](https://github.com/cds-snc/cds-superset/issues/550)) ([ed4140f](https://github.com/cds-snc/cds-superset/commit/ed4140f71ee3b159667dee06c96502ef6e9c8127))
* **deps:** update dependency pyathena to v3.18.0 ([#552](https://github.com/cds-snc/cds-superset/issues/552)) ([84a9569](https://github.com/cds-snc/cds-superset/commit/84a9569a8b9bc42b00a807f741e8220efdf53c7e))

## [3.5.2](https://github.com/cds-snc/cds-superset/compare/v3.5.1...v3.5.2) (2025-09-11)


### Bug Fixes

* upgrade VPC to add SSH/RDP NACL block ([#548](https://github.com/cds-snc/cds-superset/issues/548)) ([609de00](https://github.com/cds-snc/cds-superset/commit/609de0004ec9ff4f9f111d4da6c17ed71c1a3016))

## [3.5.1](https://github.com/cds-snc/cds-superset/compare/v3.5.0...v3.5.1) (2025-09-10)


### Bug Fixes

* increase CloudWatch log retention to 365 days ([#547](https://github.com/cds-snc/cds-superset/issues/547)) ([a2bcd65](https://github.com/cds-snc/cds-superset/commit/a2bcd65ff05877813a682e61aa2c28ff2bf75401))
* set permanent session lifetime ([#545](https://github.com/cds-snc/cds-superset/issues/545)) ([01b6e43](https://github.com/cds-snc/cds-superset/commit/01b6e4356cb7ebe17ff162478e03284eaf0e74d1))

## [3.5.0](https://github.com/cds-snc/cds-superset/compare/v3.4.0...v3.5.0) (2025-09-08)


### Features

* add Terraform static analysis and drift check workflows ([#537](https://github.com/cds-snc/cds-superset/issues/537)) ([4ddd315](https://github.com/cds-snc/cds-superset/commit/4ddd315819079c3de18d200180681e9f9a718e72))


### Bug Fixes

* apply cache changes immediately ([#539](https://github.com/cds-snc/cds-superset/issues/539)) ([4fa75e6](https://github.com/cds-snc/cds-superset/commit/4fa75e69854f253049e6c7f2454b2aed7ff08dbf))
* set encryption mode of cache ([#540](https://github.com/cds-snc/cds-superset/issues/540)) ([3a673af](https://github.com/cds-snc/cds-superset/commit/3a673af80956511b60c855f0a414a7b176890840))


### Miscellaneous Chores

* **deps:** update actions/dependency-review-action action to v4.7.3 ([#542](https://github.com/cds-snc/cds-superset/issues/542)) ([cc9f704](https://github.com/cds-snc/cds-superset/commit/cc9f704c28e3f053f16371064bece3ef118f6820))
* **deps:** update dependency authlib to v1.6.3 ([#543](https://github.com/cds-snc/cds-superset/issues/543)) ([ad1345c](https://github.com/cds-snc/cds-superset/commit/ad1345cf2ddb84baf611067a9519a86431da1870))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to b387f79 ([#541](https://github.com/cds-snc/cds-superset/issues/541)) ([b33f8c7](https://github.com/cds-snc/cds-superset/commit/b33f8c74b6de634567435ffcd1a62fae49ca4e88))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.7.0 ([#544](https://github.com/cds-snc/cds-superset/issues/544)) ([382cfa6](https://github.com/cds-snc/cds-superset/commit/382cfa6e807db0a8c769d4e984982aaf5201cc11))

## [3.4.0](https://github.com/cds-snc/cds-superset/compare/v3.3.1...v3.4.0) (2025-09-04)


### Features

* add system use notification ([#536](https://github.com/cds-snc/cds-superset/issues/536)) ([07bd3ae](https://github.com/cds-snc/cds-superset/commit/07bd3ae36efbe8ef1a8ad9b012dc9a7ba03435f8))
* set the Superset log format and level ([#534](https://github.com/cds-snc/cds-superset/issues/534)) ([f2d7af0](https://github.com/cds-snc/cds-superset/commit/f2d7af04ce34d1701a5ab7114e36107e4e2ae605))

## [3.3.1](https://github.com/cds-snc/cds-superset/compare/v3.3.0...v3.3.1) (2025-09-02)


### Miscellaneous Chores

* suppress invalid SQL query error ([#531](https://github.com/cds-snc/cds-superset/issues/531)) ([509cbbe](https://github.com/cds-snc/cds-superset/commit/509cbbe1306f3584798f384fca07b769afb75f3c))

## [3.3.0](https://github.com/cds-snc/cds-superset/compare/v3.2.0...v3.3.0) (2025-09-02)


### Features

* add security headers ([#527](https://github.com/cds-snc/cds-superset/issues/527)) ([74cef48](https://github.com/cds-snc/cds-superset/commit/74cef482183c7839b456e4fb48aa98e4d2045f03))
* improve session authenticity protection ([#525](https://github.com/cds-snc/cds-superset/issues/525)) ([a2d601f](https://github.com/cds-snc/cds-superset/commit/a2d601f4e782a5ff9b2551eb77f47fdded544a3c))


### Miscellaneous Chores

* **deps:** update actions/checkout action to v5 ([#530](https://github.com/cds-snc/cds-superset/issues/530)) ([ebbee33](https://github.com/cds-snc/cds-superset/commit/ebbee33f4704d4135eb515e4601e59dec8b8a3f2))
* **deps:** update all non-major github action dependencies ([#528](https://github.com/cds-snc/cds-superset/issues/528)) ([6efeb5d](https://github.com/cds-snc/cds-superset/commit/6efeb5dce1e03878688ea46b9af6de713c321e45))
* **deps:** update dependency authlib to v1.6.2 ([#529](https://github.com/cds-snc/cds-superset/issues/529)) ([0c6adea](https://github.com/cds-snc/cds-superset/commit/0c6adea8d4fabd8fba3b546161e97dfd678ea171))

## [3.2.0](https://github.com/cds-snc/cds-superset/compare/v3.1.5...v3.2.0) (2025-08-28)


### Features

* add GCDS tables ([#523](https://github.com/cds-snc/cds-superset/issues/523)) ([a7a2b60](https://github.com/cds-snc/cds-superset/commit/a7a2b60b04f0d5e3049c2cc77667a28f39573b8a))

## [3.1.5](https://github.com/cds-snc/cds-superset/compare/v3.1.4...v3.1.5) (2025-08-27)


### Bug Fixes

* suppress thumbnail cache alarms ([#521](https://github.com/cds-snc/cds-superset/issues/521)) ([7f6bd32](https://github.com/cds-snc/cds-superset/commit/7f6bd32dd4ce433b49c22d3244d40135bda82571))

## [3.1.4](https://github.com/cds-snc/cds-superset/compare/v3.1.3...v3.1.4) (2025-08-25)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#515](https://github.com/cds-snc/cds-superset/issues/515)) ([4c14666](https://github.com/cds-snc/cds-superset/commit/4c14666ab6588dccfba4088d92499ba00e74d78e))
* **deps:** lock file maintenance ([#520](https://github.com/cds-snc/cds-superset/issues/520)) ([7fd6247](https://github.com/cds-snc/cds-superset/commit/7fd6247164febab84e7cca3f5202dcefbf6f435c))
* **deps:** update all non-major github action dependencies ([#513](https://github.com/cds-snc/cds-superset/issues/513)) ([055e560](https://github.com/cds-snc/cds-superset/commit/055e5601eacdd512835d3acc6d3b425270aa422a))
* **deps:** update all non-major github action dependencies ([#518](https://github.com/cds-snc/cds-superset/issues/518)) ([75797c2](https://github.com/cds-snc/cds-superset/commit/75797c272096ef9e622eb82af0507477dd66b4df))
* **deps:** update apache/superset:5.0.0 docker digest to ac98e93 ([#517](https://github.com/cds-snc/cds-superset/issues/517)) ([9cec3fb](https://github.com/cds-snc/cds-superset/commit/9cec3fbb80c64d8b11ae1625899ba18e8a9bcd6e))
* **deps:** update dependency pyathena to v3.17.0 ([#514](https://github.com/cds-snc/cds-superset/issues/514)) ([b5275e0](https://github.com/cds-snc/cds-superset/commit/b5275e0817e411ed0cdf815ebff267a12dcc19e5))
* **deps:** update dependency pyathena to v3.17.1 ([#519](https://github.com/cds-snc/cds-superset/issues/519)) ([3fe0e6a](https://github.com/cds-snc/cds-superset/commit/3fe0e6a74db5dc9d196b7b92a0868caacba6c68f))

## [3.1.3](https://github.com/cds-snc/cds-superset/compare/v3.1.2...v3.1.3) (2025-08-11)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#511](https://github.com/cds-snc/cds-superset/issues/511)) ([09489d1](https://github.com/cds-snc/cds-superset/commit/09489d10ac3e84080a1dc6ff4b64c44237a934d1))
* **deps:** update dependency pyathena to v3.16.0 ([#510](https://github.com/cds-snc/cds-superset/issues/510)) ([584a7ff](https://github.com/cds-snc/cds-superset/commit/584a7ffc907f2ec275514b0334b48f8d7d8292b9))
* **deps:** update github/codeql-action action to v3.29.7 ([#509](https://github.com/cds-snc/cds-superset/issues/509)) ([92ad7f6](https://github.com/cds-snc/cds-superset/commit/92ad7f6d140d2b0f986221894adc8b0518db2dce))

## [3.1.2](https://github.com/cds-snc/cds-superset/compare/v3.1.1...v3.1.2) (2025-08-08)


### Bug Fixes

* increase app and celery memory ([#507](https://github.com/cds-snc/cds-superset/issues/507)) ([9d93fe6](https://github.com/cds-snc/cds-superset/commit/9d93fe637765d01f841933adf4990d46d4457fd5))

## [3.1.1](https://github.com/cds-snc/cds-superset/compare/v3.1.0...v3.1.1) (2025-08-08)


### Bug Fixes

* add SES complain/bounce alarms ([#505](https://github.com/cds-snc/cds-superset/issues/505)) ([1a7c749](https://github.com/cds-snc/cds-superset/commit/1a7c7498df0e4363de6f02a9c21610b7dc855033))

## [3.1.0](https://github.com/cds-snc/cds-superset/compare/v3.0.0...v3.1.0) (2025-08-07)


### Features

* add SMTP config for email reports ([#502](https://github.com/cds-snc/cds-superset/issues/502)) ([239da41](https://github.com/cds-snc/cds-superset/commit/239da4125c75d5e85d4f29c16ded13f5d2082187))


### Bug Fixes

* SMTP config and allow port 465 ([#504](https://github.com/cds-snc/cds-superset/issues/504)) ([365ef92](https://github.com/cds-snc/cds-superset/commit/365ef921738b31d568610eda22dc4506758a1c78))

## [3.0.0](https://github.com/cds-snc/cds-superset/compare/v2.22.5...v3.0.0) (2025-08-05)


### ⚠ BREAKING CHANGES

* upgrade to Superset v5 ([#487](https://github.com/cds-snc/cds-superset/issues/487))

### Features

* add SES for SMTP server ([#497](https://github.com/cds-snc/cds-superset/issues/497)) ([40c8eb4](https://github.com/cds-snc/cds-superset/commit/40c8eb4ba316646f09c0f907b4cad24155b8e929))
* enable alerts and thumbnails ([#493](https://github.com/cds-snc/cds-superset/issues/493)) ([726680f](https://github.com/cds-snc/cds-superset/commit/726680f61ccee547005a2f7b4efd22aa5e514d03))
* upgrade to Superset v5 ([#487](https://github.com/cds-snc/cds-superset/issues/487)) ([6f532ae](https://github.com/cds-snc/cds-superset/commit/6f532ae989791361a615f5408d9f15392344b2d1))


### Bug Fixes

* add missing translations files ([#492](https://github.com/cds-snc/cds-superset/issues/492)) ([3753585](https://github.com/cds-snc/cds-superset/commit/3753585e4583852c1c412c4ae2223a2eec31947a))
* database upgrade task CPU architecture ([#489](https://github.com/cds-snc/cds-superset/issues/489)) ([94e143e](https://github.com/cds-snc/cds-superset/commit/94e143e0e703d00190486bbdb75370931487deaa))
* import database integration tests only for app config ([#490](https://github.com/cds-snc/cds-superset/issues/490)) ([84c8945](https://github.com/cds-snc/cds-superset/commit/84c894503a807bf8a3d79868277c9510756fc78c))
* move common variables into main vars file ([#498](https://github.com/cds-snc/cds-superset/issues/498)) ([d26dd2c](https://github.com/cds-snc/cds-superset/commit/d26dd2c2442ec1ba5a7273757f05b085ceeb1bd0))
* suppress thumbnail generate time out ([#501](https://github.com/cds-snc/cds-superset/issues/501)) ([c016920](https://github.com/cds-snc/cds-superset/commit/c016920a8cd67f03af9cee196ef3dd0d0fe6364c))
* thumbnail generation and increase screenshot resolution ([#494](https://github.com/cds-snc/cds-superset/issues/494)) ([bfb64f7](https://github.com/cds-snc/cds-superset/commit/bfb64f749e4a139e3e08aa46e0f130618d362216))
* wait for database upgrade to complete ([#491](https://github.com/cds-snc/cds-superset/issues/491)) ([5eedf3e](https://github.com/cds-snc/cds-superset/commit/5eedf3ef8523a9a9c8f1e9f53b23017e802c6a70))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#500](https://github.com/cds-snc/cds-superset/issues/500)) ([45b9d43](https://github.com/cds-snc/cds-superset/commit/45b9d43152e2c704aec1b689241328c035fe698c))
* **deps:** update all non-major github action dependencies ([#495](https://github.com/cds-snc/cds-superset/issues/495)) ([36edbf2](https://github.com/cds-snc/cds-superset/commit/36edbf244b4220f94b28230fafcaf1964ea5db83))
* **deps:** update dependency redis to v5.3.1 ([#496](https://github.com/cds-snc/cds-superset/issues/496)) ([7a22d3f](https://github.com/cds-snc/cds-superset/commit/7a22d3f31efa5987ef50b9f6e8e0410263d8fad9))
* suppress thumbnail retrieval error ([#499](https://github.com/cds-snc/cds-superset/issues/499)) ([8505064](https://github.com/cds-snc/cds-superset/commit/850506429f8d6a29204f4da1a3c30061392cfdf6))

## [2.22.5](https://github.com/cds-snc/cds-superset/compare/v2.22.4...v2.22.5) (2025-07-30)


### Bug Fixes

* remove the dashboard cache warmup scheduled task ([#484](https://github.com/cds-snc/cds-superset/issues/484)) ([e705aaf](https://github.com/cds-snc/cds-superset/commit/e705aaff3833b297feb622e18d666a0d08f08775))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#486](https://github.com/cds-snc/cds-superset/issues/486)) ([a9a33da](https://github.com/cds-snc/cds-superset/commit/a9a33dab79b7dedd8aabc5115b1414aa590cedbf))

## [2.22.4](https://github.com/cds-snc/cds-superset/compare/v2.22.3...v2.22.4) (2025-07-28)


### Miscellaneous Chores

* **deps:** update dependency authlib to v1.6.1 ([#482](https://github.com/cds-snc/cds-superset/issues/482)) ([e7f31fd](https://github.com/cds-snc/cds-superset/commit/e7f31fdf99821bb4734bee35d19aea98adbe2e82))
* **deps:** update dependency pyathena to v3.15.0 ([#481](https://github.com/cds-snc/cds-superset/issues/481)) ([a286b3d](https://github.com/cds-snc/cds-superset/commit/a286b3dd3d5ce27acc1921ac14f3b15a441db6a2))

## [2.22.3](https://github.com/cds-snc/cds-superset/compare/v2.22.2...v2.22.3) (2025-07-21)


### Miscellaneous Chores

* **deps:** update apache/superset docker tag to v4.1.3 ([#479](https://github.com/cds-snc/cds-superset/issues/479)) ([12b48d6](https://github.com/cds-snc/cds-superset/commit/12b48d61956e10f0e4c55627e8ee14345016c6b2))
* **deps:** update github/codeql-action action to v3.29.2 ([#478](https://github.com/cds-snc/cds-superset/issues/478)) ([a6e79ea](https://github.com/cds-snc/cds-superset/commit/a6e79ea7142496c948dd2b8f944c7653ea6c26ab))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 5d19b08 ([#477](https://github.com/cds-snc/cds-superset/issues/477)) ([2be166e](https://github.com/cds-snc/cds-superset/commit/2be166ee86c31c37770bc17134082ff2c5ab070b))

## [2.22.2](https://github.com/cds-snc/cds-superset/compare/v2.22.1...v2.22.2) (2025-07-10)


### Bug Fixes

* upgrade to latest version of gunicorn ([#475](https://github.com/cds-snc/cds-superset/issues/475)) ([7f90e4a](https://github.com/cds-snc/cds-superset/commit/7f90e4a4bc8fe94aa03ab35bd2a18db8efc7c7f8))

## [2.22.1](https://github.com/cds-snc/cds-superset/compare/v2.22.0...v2.22.1) (2025-07-10)


### Bug Fixes

* add `ecpg` to validate SQL syntax ([#474](https://github.com/cds-snc/cds-superset/issues/474)) ([ee56237](https://github.com/cds-snc/cds-superset/commit/ee562378ee014c8e05759a8f34cfc2bec8b47641))
* remove dev dependencies from base image ([#472](https://github.com/cds-snc/cds-superset/issues/472)) ([07107e2](https://github.com/cds-snc/cds-superset/commit/07107e2fccff55f103175cd68bb20c7889c54719))

## [2.22.0](https://github.com/cds-snc/cds-superset/compare/v2.21.2...v2.22.0) (2025-07-09)


### Features

* enable Anti DDoS WAF ACL rule ([#469](https://github.com/cds-snc/cds-superset/issues/469)) ([b59c77b](https://github.com/cds-snc/cds-superset/commit/b59c77be0d8e094ee9c055791cb067e930ba3a14))


### Bug Fixes

* WAF anti-DDoS manage rule config ([#471](https://github.com/cds-snc/cds-superset/issues/471)) ([ee9fac4](https://github.com/cds-snc/cds-superset/commit/ee9fac429a3c98ea63d752d85a0b1ec2bec8fcce))

## [2.21.2](https://github.com/cds-snc/cds-superset/compare/v2.21.1...v2.21.2) (2025-07-07)


### Miscellaneous Chores

* **deps:** update all minor dependencies ([#466](https://github.com/cds-snc/cds-superset/issues/466)) ([830aca4](https://github.com/cds-snc/cds-superset/commit/830aca41d009f329d9aee7c4f7912bf65e07176e))
* **deps:** update all non-major github action dependencies ([#464](https://github.com/cds-snc/cds-superset/issues/464)) ([708eb83](https://github.com/cds-snc/cds-superset/commit/708eb832e7bd9a7cef306bb39dbf5561e5eeea62))
* **deps:** update all non-major github action dependencies ([#468](https://github.com/cds-snc/cds-superset/issues/468)) ([c9548fb](https://github.com/cds-snc/cds-superset/commit/c9548fb42738363761381fc1810ada6631eefe62))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.6.2 ([#465](https://github.com/cds-snc/cds-superset/issues/465)) ([52d799a](https://github.com/cds-snc/cds-superset/commit/52d799a63ce8d62eb90b9d76f36ab01990e57359))

## [2.21.1](https://github.com/cds-snc/cds-superset/compare/v2.21.0...v2.21.1) (2025-06-25)


### Bug Fixes

* switch to Sentinel forwarder to capture role grants ([#462](https://github.com/cds-snc/cds-superset/issues/462)) ([3efd88b](https://github.com/cds-snc/cds-superset/commit/3efd88bec77aae3a87b341835d705f0810197fa6))

## [2.21.0](https://github.com/cds-snc/cds-superset/compare/v2.20.0...v2.21.0) (2025-06-23)


### Features

* add alarm for privileged role grants ([#460](https://github.com/cds-snc/cds-superset/issues/460)) ([a79498e](https://github.com/cds-snc/cds-superset/commit/a79498ec770a55d353775b85b40e25926413a6c2))


### Bug Fixes

* pin GitHub actions to commit SHAs ([#453](https://github.com/cds-snc/cds-superset/issues/453)) ([f936a34](https://github.com/cds-snc/cds-superset/commit/f936a34d9eba01ad1e9aace2efca74b200cbfb10))
* privileged role grant regular expression ([#461](https://github.com/cds-snc/cds-superset/issues/461)) ([d0394d0](https://github.com/cds-snc/cds-superset/commit/d0394d0a940848c97d1a405b855c373e61c5d079))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#458](https://github.com/cds-snc/cds-superset/issues/458)) ([c8060b2](https://github.com/cds-snc/cds-superset/commit/c8060b292c6d26f3866efdab467bf75900a7712c))
* **deps:** update all non-major github action dependencies ([#456](https://github.com/cds-snc/cds-superset/issues/456)) ([3e7f33a](https://github.com/cds-snc/cds-superset/commit/3e7f33aba7e3e6f2ce1e237742f5f321d956b7ab))
* **deps:** update terraform aws to v6 ([#459](https://github.com/cds-snc/cds-superset/issues/459)) ([5911aa0](https://github.com/cds-snc/cds-superset/commit/5911aa0d9431676b6cc34af5295c7c8f43e63ccf))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.5.1 ([#457](https://github.com/cds-snc/cds-superset/issues/457)) ([9c7b31f](https://github.com/cds-snc/cds-superset/commit/9c7b31fb206b0691ef15abb6d7475282d8824993))
* synced local '.github/workflows/backstage-catalog-helper.yml' with remote 'tools/sre_file_sync/backstage-catalog-helper.yml' ([#455](https://github.com/cds-snc/cds-superset/issues/455)) ([f90ebfe](https://github.com/cds-snc/cds-superset/commit/f90ebfe397ee6d3179d800dca7fdc7a2dd87ece3))

## [2.20.0](https://github.com/cds-snc/cds-superset/compare/v2.19.0...v2.20.0) (2025-06-17)


### Features

* add Slack notification for Security PRs ([#448](https://github.com/cds-snc/cds-superset/issues/448)) ([b7dc4d4](https://github.com/cds-snc/cds-superset/commit/b7dc4d43136b0e3e6ca1271ec401f2e9c7324ad9))
* enable AWS Shield Advanced ([#451](https://github.com/cds-snc/cds-superset/issues/451)) ([bbd2e0a](https://github.com/cds-snc/cds-superset/commit/bbd2e0afd8494d488ad0b00f2b666e51f473984b))


### Bug Fixes

* add automatic block rule for Shield Advanced ([#452](https://github.com/cds-snc/cds-superset/issues/452)) ([aeafa49](https://github.com/cds-snc/cds-superset/commit/aeafa491ba8f9ad7e83d53df7478489e0152a1ac))
* update CODEOWNERS for our team ([#446](https://github.com/cds-snc/cds-superset/issues/446)) ([b0e0da2](https://github.com/cds-snc/cds-superset/commit/b0e0da2a469a6e00beff38d160542c68743fb2d4))


### Miscellaneous Chores

* **deps:** update github/codeql-action action to v3.28.19 ([#449](https://github.com/cds-snc/cds-superset/issues/449)) ([ec86906](https://github.com/cds-snc/cds-superset/commit/ec86906c1a48651ff665aa35b393c2d9243a8b66))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.5.0 ([#450](https://github.com/cds-snc/cds-superset/issues/450)) ([9b2b3ad](https://github.com/cds-snc/cds-superset/commit/9b2b3adb10d628ccffa1e85dd62e4e5a34829922))

## [2.19.0](https://github.com/cds-snc/cds-superset/compare/v2.18.3...v2.19.0) (2025-06-10)


### Features

* create Notify Prod data IAM role ([#445](https://github.com/cds-snc/cds-superset/issues/445)) ([c8025c7](https://github.com/cds-snc/cds-superset/commit/c8025c72a6281768e3c8c73eb7e4b9a30978b1c7))


### Bug Fixes

* architecture diagram account label ([#443](https://github.com/cds-snc/cds-superset/issues/443)) ([6da9920](https://github.com/cds-snc/cds-superset/commit/6da9920376d9506188435b0df5b35914c89e3ab5))

## [2.18.3](https://github.com/cds-snc/cds-superset/compare/v2.18.2...v2.18.3) (2025-06-09)


### Documentation

* add architectural diagram ([#442](https://github.com/cds-snc/cds-superset/issues/442)) ([5f8a79e](https://github.com/cds-snc/cds-superset/commit/5f8a79efd6b8ae03956568474707cdbe251aff40))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#439](https://github.com/cds-snc/cds-superset/issues/439)) ([06e66d2](https://github.com/cds-snc/cds-superset/commit/06e66d2f6855f0b3763fa82130174cb79caf9ce1))
* **deps:** update all patch dependencies ([#437](https://github.com/cds-snc/cds-superset/issues/437)) ([62ab349](https://github.com/cds-snc/cds-superset/commit/62ab349c3af6948f8d8cb13d20d2212b6aeda27a))
* **deps:** update aws-actions/amazon-ecs-render-task-definition action to v1.7.3 ([#438](https://github.com/cds-snc/cds-superset/issues/438)) ([84f38de](https://github.com/cds-snc/cds-superset/commit/84f38de3c933d244be4394e6d605bd2b75b6519e))
* lower min capacity scaling of database ([#441](https://github.com/cds-snc/cds-superset/issues/441)) ([0ecc81e](https://github.com/cds-snc/cds-superset/commit/0ecc81e5e25f58c9bd525187583edb9e7f619019))

## [2.18.2](https://github.com/cds-snc/cds-superset/compare/v2.18.1...v2.18.2) (2025-06-02)


### Bug Fixes

* drop support for TLS 1.2 connections ([#432](https://github.com/cds-snc/cds-superset/issues/432)) ([f84ead9](https://github.com/cds-snc/cds-superset/commit/f84ead9a24fa335e7c35777a44674b8d2fa3d31f))


### Miscellaneous Chores

* **deps:** update dependency authlib to v1.6.0 ([#435](https://github.com/cds-snc/cds-superset/issues/435)) ([04443be](https://github.com/cds-snc/cds-superset/commit/04443be497ffb797a6d826a8c2c824cd6456c2f9))
* **deps:** update dependency pyathena to v3.14.1 ([#436](https://github.com/cds-snc/cds-superset/issues/436)) ([e75a3e8](https://github.com/cds-snc/cds-superset/commit/e75a3e8e16cf3d827ed18169dcbf24c859e1f529))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to c283798 ([#434](https://github.com/cds-snc/cds-superset/issues/434)) ([60be36a](https://github.com/cds-snc/cds-superset/commit/60be36a5ec47d4b3265373612c5ab55dffed09d6))

## [2.18.1](https://github.com/cds-snc/cds-superset/compare/v2.18.0...v2.18.1) (2025-05-30)


### Bug Fixes

* remove port 80 load balancer listener ([#430](https://github.com/cds-snc/cds-superset/issues/430)) ([73d87c7](https://github.com/cds-snc/cds-superset/commit/73d87c76aa3a06b9ee81b89bd24f5c5beecfdaab))

## [2.18.0](https://github.com/cds-snc/cds-superset/compare/v2.17.0...v2.18.0) (2025-05-29)


### Features

* enable pgAudit query logging ([#422](https://github.com/cds-snc/cds-superset/issues/422)) ([0e74b2c](https://github.com/cds-snc/cds-superset/commit/0e74b2c43ab7339e238ff4ff9fc7affb98b5bd18))


### Miscellaneous Chores

* remove the old Redis cache ([#428](https://github.com/cds-snc/cds-superset/issues/428)) ([a2c9cdf](https://github.com/cds-snc/cds-superset/commit/a2c9cdf5fe16f580487cd4fda249c9497fa020cd))

## [2.17.0](https://github.com/cds-snc/cds-superset/compare/v2.16.0...v2.17.0) (2025-05-29)


### Features

* switch to the fully operational Valkey cluster ([#426](https://github.com/cds-snc/cds-superset/issues/426)) ([236f729](https://github.com/cds-snc/cds-superset/commit/236f72993f8bfa82f4f1cb46cab4d12c13da621e))

## [2.16.0](https://github.com/cds-snc/cds-superset/compare/v2.15.0...v2.16.0) (2025-05-29)


### Features

* switch to Valkey caching engine ([#423](https://github.com/cds-snc/cds-superset/issues/423)) ([7a7537d](https://github.com/cds-snc/cds-superset/commit/7a7537d98e1cfb83a7753633ab02901b0c661a64))


### Bug Fixes

* creation of the Valkey memcache cluster ([#425](https://github.com/cds-snc/cds-superset/issues/425)) ([6e92391](https://github.com/cds-snc/cds-superset/commit/6e92391b26d3f1b43cc6f3cb5e47d00a02075ee4))

## [2.15.0](https://github.com/cds-snc/cds-superset/compare/v2.14.11...v2.15.0) (2025-05-28)


### Features

* require SSL for database connection ([#420](https://github.com/cds-snc/cds-superset/issues/420)) ([4d0ffd4](https://github.com/cds-snc/cds-superset/commit/4d0ffd444539b091ad2b3b165dea9e159fb95ce8))

## [2.14.11](https://github.com/cds-snc/cds-superset/compare/v2.14.10...v2.14.11) (2025-05-26)


### Bug Fixes

* race condition to retrieve commit SHA ([#419](https://github.com/cds-snc/cds-superset/issues/419)) ([c289834](https://github.com/cds-snc/cds-superset/commit/c289834f666e2a57111b6d6f3830fde7207fa903))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#417](https://github.com/cds-snc/cds-superset/issues/417)) ([ec3c4c4](https://github.com/cds-snc/cds-superset/commit/ec3c4c44476f00f8a6664865a1df73ce3c4e23a6))
* **deps:** update all non-major github action dependencies ([#414](https://github.com/cds-snc/cds-superset/issues/414)) ([0f306d8](https://github.com/cds-snc/cds-superset/commit/0f306d83f0e1409f6c2bb0a420b2531f340f7ceb))
* **deps:** update dependency pyathena to v3.14.0 ([#416](https://github.com/cds-snc/cds-superset/issues/416)) ([d4a09af](https://github.com/cds-snc/cds-superset/commit/d4a09afa30d2bd37eb57d3f0e13999c957481733))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.4.6 ([#415](https://github.com/cds-snc/cds-superset/issues/415)) ([0e046a8](https://github.com/cds-snc/cds-superset/commit/0e046a8beff03974c83161a275aebe9a3584e844))

## [2.14.10](https://github.com/cds-snc/cds-superset/compare/v2.14.9...v2.14.10) (2025-05-23)


### Bug Fixes

* do not consider no tables as an error ([#411](https://github.com/cds-snc/cds-superset/issues/411)) ([cc8d4de](https://github.com/cds-snc/cds-superset/commit/cc8d4de2a1933ce776f36d726a15c863b558a737))
* force translation of top level menu items ([#413](https://github.com/cds-snc/cds-superset/issues/413)) ([7ee10a2](https://github.com/cds-snc/cds-superset/commit/7ee10a25adff07881a133b4d51859cde6ddef843))

## [2.14.9](https://github.com/cds-snc/cds-superset/compare/v2.14.8...v2.14.9) (2025-05-20)


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#409](https://github.com/cds-snc/cds-superset/issues/409)) ([86b0561](https://github.com/cds-snc/cds-superset/commit/86b05617a044ec5abd9da86964b77f2e2d8a5b9e))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.4.5 ([#408](https://github.com/cds-snc/cds-superset/issues/408)) ([4ff244d](https://github.com/cds-snc/cds-superset/commit/4ff244dcc26142bbd720c7ea5bbd97b6464b38f8))

## [2.14.8](https://github.com/cds-snc/cds-superset/compare/v2.14.7...v2.14.8) (2025-05-15)


### Bug Fixes

* route failed workflow notifications to correct channel ([#406](https://github.com/cds-snc/cds-superset/issues/406)) ([7cbeee0](https://github.com/cds-snc/cds-superset/commit/7cbeee002bbb1da61e8d0c909c83c196d350c96c))

## [2.14.7](https://github.com/cds-snc/cds-superset/compare/v2.14.6...v2.14.7) (2025-05-15)


### Bug Fixes

* add Staging Data Lake IAM roles ([#402](https://github.com/cds-snc/cds-superset/issues/402)) ([889afd1](https://github.com/cds-snc/cds-superset/commit/889afd1d1b0b722d0f175341bd2b4129d55c8119))
* revert the description change for the data catalog ([#405](https://github.com/cds-snc/cds-superset/issues/405)) ([621c668](https://github.com/cds-snc/cds-superset/commit/621c668aa42a6f263b7fea610c0fd974bf9f9ed8))
* Superset IAM roles used to access the Data Lake ([#404](https://github.com/cds-snc/cds-superset/issues/404)) ([a4bc8e4](https://github.com/cds-snc/cds-superset/commit/a4bc8e4c0170fa3eb27b25cbd700a6caf2f871ce))

## [2.14.6](https://github.com/cds-snc/cds-superset/compare/v2.14.5...v2.14.6) (2025-05-13)


### Bug Fixes

* add more missing permissions to our custom roles ([#400](https://github.com/cds-snc/cds-superset/issues/400)) ([9efddb8](https://github.com/cds-snc/cds-superset/commit/9efddb8aa2e936c52c10cf3b416c71acdebe9277))

## [2.14.5](https://github.com/cds-snc/cds-superset/compare/v2.14.4...v2.14.5) (2025-05-13)


### Bug Fixes

* add prophet dependency for predictive analytics ([#399](https://github.com/cds-snc/cds-superset/issues/399)) ([5acd40f](https://github.com/cds-snc/cds-superset/commit/5acd40f4389004c4f77c36d0c5c428132bf95857))


### Miscellaneous Chores

* cleanup unused folder ([#396](https://github.com/cds-snc/cds-superset/issues/396)) ([9a4cfbc](https://github.com/cds-snc/cds-superset/commit/9a4cfbc1633f5b7649ac73ed8e11e2c36d230c88))
* **deps:** update all non-major github action dependencies ([#394](https://github.com/cds-snc/cds-superset/issues/394)) ([8be5b54](https://github.com/cds-snc/cds-superset/commit/8be5b5498ff438cd344ef217ac9b283b564f1869))
* **deps:** update dependency redis to v5.3.0 ([#395](https://github.com/cds-snc/cds-superset/issues/395)) ([1d60450](https://github.com/cds-snc/cds-superset/commit/1d60450ced5c37b1f13fd5485e1583a98d647fae))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 76a2d99 ([#393](https://github.com/cds-snc/cds-superset/issues/393)) ([e63e007](https://github.com/cds-snc/cds-superset/commit/e63e00733b3a2f4de9c1c2f374c4cf09a1878bd6))
* suppress generic PostgresSQL errors ([#398](https://github.com/cds-snc/cds-superset/issues/398)) ([489fb8f](https://github.com/cds-snc/cds-superset/commit/489fb8f2842302f3f0b5ff044b1020c6d365f2e9))

## [2.14.4](https://github.com/cds-snc/cds-superset/compare/v2.14.3...v2.14.4) (2025-05-06)


### Bug Fixes

* permissions for `WriteData` role ([#391](https://github.com/cds-snc/cds-superset/issues/391)) ([eaea7ba](https://github.com/cds-snc/cds-superset/commit/eaea7ba73fc8fedb92ccc0ccc35ec3cabe3d23e4))

## [2.14.3](https://github.com/cds-snc/cds-superset/compare/v2.14.2...v2.14.3) (2025-05-05)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#389](https://github.com/cds-snc/cds-superset/issues/389)) ([f572803](https://github.com/cds-snc/cds-superset/commit/f572803f6e81791b4eeec005a964aa63f9a2202b))
* **deps:** update all non-major github action dependencies ([#386](https://github.com/cds-snc/cds-superset/issues/386)) ([968af9b](https://github.com/cds-snc/cds-superset/commit/968af9b5571e889530cc8b8ba53f0dece6d87e50))
* **deps:** update dependency pyathena to v3.13.0 ([#388](https://github.com/cds-snc/cds-superset/issues/388)) ([c20342e](https://github.com/cds-snc/cds-superset/commit/c20342ee29541d9873d40489242209112f21860a))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.4.2 ([#387](https://github.com/cds-snc/cds-superset/issues/387)) ([8f14dab](https://github.com/cds-snc/cds-superset/commit/8f14dabec7e51744e4f56ed29f5d37cb893b91e3))

## [2.14.2](https://github.com/cds-snc/cds-superset/compare/v2.14.1...v2.14.2) (2025-04-29)


### Miscellaneous Chores

* switch to CDS Release Bot ([#384](https://github.com/cds-snc/cds-superset/issues/384)) ([953f6d7](https://github.com/cds-snc/cds-superset/commit/953f6d71a27c5a3f9dec58818c4ba671d4628acd))

## [2.14.1](https://github.com/cds-snc/cds-superset/compare/v2.14.0...v2.14.1) (2025-04-28)


### Bug Fixes

* allow CacheWarmer access to all data ([#382](https://github.com/cds-snc/cds-superset/issues/382)) ([7c8005a](https://github.com/cds-snc/cds-superset/commit/7c8005a9879b6a8d8508a3775116b2225a6637ed))

## [2.14.0](https://github.com/cds-snc/cds-superset/compare/v2.13.0...v2.14.0) (2025-04-28)


### Features

* allow some 4XX responses through the IP blocklist ([#380](https://github.com/cds-snc/cds-superset/issues/380)) ([89ecedb](https://github.com/cds-snc/cds-superset/commit/89ecedb80a0e4f73162551f75516cbfe9e56fe36))


### Miscellaneous Chores

* **deps:** update cds-snc/terraform-plan action to v3.4.2 ([#379](https://github.com/cds-snc/cds-superset/issues/379)) ([1e4c9fb](https://github.com/cds-snc/cds-superset/commit/1e4c9fbf6a504de9344723c2fd9f973d94101333))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v7.4.3 ([#381](https://github.com/cds-snc/cds-superset/issues/381)) ([359b330](https://github.com/cds-snc/cds-superset/commit/359b330e75f99fbf8f6204704793d7b746a4ea92))
* synced local '.github/workflows/backstage-catalog-helper.yml' with remote 'tools/sre_file_sync/backstage-catalog-helper.yml' ([#377](https://github.com/cds-snc/cds-superset/issues/377)) ([dae32a4](https://github.com/cds-snc/cds-superset/commit/dae32a4dfad4fa149130f2591a1a40cfda6f2f7e))

## [2.13.0](https://github.com/cds-snc/cds-superset/compare/v2.12.2...v2.13.0) (2025-04-22)


### Features

* add `PlatformUser` role ([#375](https://github.com/cds-snc/cds-superset/issues/375)) ([19c85bc](https://github.com/cds-snc/cds-superset/commit/19c85bcfe83c0cfcfd794af76b035faa17bd88b3))

## [2.12.2](https://github.com/cds-snc/cds-superset/compare/v2.12.1...v2.12.2) (2025-04-22)


### Bug Fixes

* add missing API time range permission ([#373](https://github.com/cds-snc/cds-superset/issues/373)) ([d427c38](https://github.com/cds-snc/cds-superset/commit/d427c38cc0869fc412a0dd6fa923c3d68a30d994))

## [2.12.1](https://github.com/cds-snc/cds-superset/compare/v2.12.0...v2.12.1) (2025-04-22)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#370](https://github.com/cds-snc/cds-superset/issues/370)) ([66085e9](https://github.com/cds-snc/cds-superset/commit/66085e9a39c6acded7260f95add78191684fa926))
* **deps:** update all non-major github action dependencies ([#369](https://github.com/cds-snc/cds-superset/issues/369)) ([0863e78](https://github.com/cds-snc/cds-superset/commit/0863e788307bfe6239f1ec34ac00cf4103d60b93))

## [2.12.0](https://github.com/cds-snc/cds-superset/compare/v2.11.0...v2.12.0) (2025-04-21)


### Features

* create GC Forms data IAM role ([#368](https://github.com/cds-snc/cds-superset/issues/368)) ([388aa26](https://github.com/cds-snc/cds-superset/commit/388aa2621ed691cff9b936adb7a4c3a1285ce005))

## [2.11.0](https://github.com/cds-snc/cds-superset/compare/v2.10.4...v2.11.0) (2025-04-14)


### Features

* create the Notify Staging IAM role ([#367](https://github.com/cds-snc/cds-superset/issues/367)) ([5f3c3b7](https://github.com/cds-snc/cds-superset/commit/5f3c3b7f1bbff3ad2914ae41ea2482082594b473))


### Miscellaneous Chores

* **deps:** update dependency authlib to v1.5.2 ([#366](https://github.com/cds-snc/cds-superset/issues/366)) ([24026d8](https://github.com/cds-snc/cds-superset/commit/24026d8ec007317ad847d033e34fe78ad7e38501))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to d67d4d2 ([#365](https://github.com/cds-snc/cds-superset/issues/365)) ([ff87e0b](https://github.com/cds-snc/cds-superset/commit/ff87e0bdf589932a72c4ac17524cad2ba853a354))
* suppress user generated alarms ([#363](https://github.com/cds-snc/cds-superset/issues/363)) ([27198e7](https://github.com/cds-snc/cds-superset/commit/27198e7eb20ac3e08722e4c0a1ad1f5d14d958fe))

## [2.10.4](https://github.com/cds-snc/cds-superset/compare/v2.10.3...v2.10.4) (2025-04-10)


### Bug Fixes

* Superset ReadOnly and WriteData roles ([#361](https://github.com/cds-snc/cds-superset/issues/361)) ([6f6d45d](https://github.com/cds-snc/cds-superset/commit/6f6d45d9bb207d2a71f88048db32ca9142de0de5))

## [2.10.3](https://github.com/cds-snc/cds-superset/compare/v2.10.2...v2.10.3) (2025-04-07)


### Bug Fixes

* skip integration test for the meta database ([#360](https://github.com/cds-snc/cds-superset/issues/360)) ([f48d694](https://github.com/cds-snc/cds-superset/commit/f48d694b164808b8c2ebdfe38eeb1b597d278d47))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#358](https://github.com/cds-snc/cds-superset/issues/358)) ([f48f742](https://github.com/cds-snc/cds-superset/commit/f48f742b2e4052a162056274f9eb52aa884d3099))
* **deps:** update actions/create-github-app-token action to v2 ([#354](https://github.com/cds-snc/cds-superset/issues/354)) ([b38030b](https://github.com/cds-snc/cds-superset/commit/b38030b2866ccac5fde1d25905dbe0d38024971a))
* **deps:** update all minor dependencies ([#357](https://github.com/cds-snc/cds-superset/issues/357)) ([c932a0d](https://github.com/cds-snc/cds-superset/commit/c932a0d5f28c9746798b35decdf006091b8878d5))
* **deps:** update all non-major github action dependencies ([#356](https://github.com/cds-snc/cds-superset/issues/356)) ([0256824](https://github.com/cds-snc/cds-superset/commit/02568249baaa3a8467c67adff46e6ab54ac3beab))
* **deps:** update apache/superset docker tag to v4.1.2 ([#355](https://github.com/cds-snc/cds-superset/issues/355)) ([a659101](https://github.com/cds-snc/cds-superset/commit/a6591010a721648bdfd360b9cd61da110ef518c7))

## [2.10.2](https://github.com/cds-snc/cds-superset/compare/v2.10.1...v2.10.2) (2025-04-01)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#352](https://github.com/cds-snc/cds-superset/issues/352)) ([7bd0cfa](https://github.com/cds-snc/cds-superset/commit/7bd0cfa3d8bfbcb631a0aa5bbd750268caff0f42))
* **deps:** update all non-major github action dependencies ([#351](https://github.com/cds-snc/cds-superset/issues/351)) ([ac03e52](https://github.com/cds-snc/cds-superset/commit/ac03e52522ecd0ac6aaa90c2359533a75ed62ab2))

## [2.10.1](https://github.com/cds-snc/cds-superset/compare/v2.10.0...v2.10.1) (2025-03-25)


### Bug Fixes

* adjust load balancer response time alarm ([#350](https://github.com/cds-snc/cds-superset/issues/350)) ([b5f31ca](https://github.com/cds-snc/cds-superset/commit/b5f31ca57c397726d89c052e0083c1c71eb98e3c))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#348](https://github.com/cds-snc/cds-superset/issues/348)) ([da986f0](https://github.com/cds-snc/cds-superset/commit/da986f0324377a332841a916ff78c56ac04a8778))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to 0b3c5ff ([#346](https://github.com/cds-snc/cds-superset/issues/346)) ([8efdf69](https://github.com/cds-snc/cds-superset/commit/8efdf69290097d67893a65f6574f9b33eb3e8c63))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.3.2 ([#347](https://github.com/cds-snc/cds-superset/issues/347)) ([c51b15d](https://github.com/cds-snc/cds-superset/commit/c51b15dabf3f43d00bf8e6d48a451bbaf3e24e6a))

## [2.10.0](https://github.com/cds-snc/cds-superset/compare/v2.9.3...v2.10.0) (2025-03-17)


### Features

* add Superset meta database configuration and enable feature flag ([#336](https://github.com/cds-snc/cds-superset/issues/336)) ([e8aef2d](https://github.com/cds-snc/cds-superset/commit/e8aef2d6be38f4141cf0750ec1e7e133e8fd03bb))
* setup superset meta db limit to 10000 ([#339](https://github.com/cds-snc/cds-superset/issues/339)) ([27bba35](https://github.com/cds-snc/cds-superset/commit/27bba35f890aef3a889bfbde85280e8d52ecdbcb))
* switch to ARM64 Docker images ([#343](https://github.com/cds-snc/cds-superset/issues/343)) ([ad13ac0](https://github.com/cds-snc/cds-superset/commit/ad13ac0034ad1b8666661eb851893b75d6fe0a08))


### Bug Fixes

* allow Celery works to perform async queries ([#337](https://github.com/cds-snc/cds-superset/issues/337)) ([4dc2055](https://github.com/cds-snc/cds-superset/commit/4dc2055a4171d3a706ff722aa9cb0c48d74acfbd))
* docker SBOM architecture ([#345](https://github.com/cds-snc/cds-superset/issues/345)) ([8ee6773](https://github.com/cds-snc/cds-superset/commit/8ee67735312dea1a0261377f190c78333d22040e))
* increase Superset meta db row limit to 100k ([#340](https://github.com/cds-snc/cds-superset/issues/340)) ([0d315c6](https://github.com/cds-snc/cds-superset/commit/0d315c687b8e303d7ed6006f3ed02e98bc29d926))
* propagate tags on new deployments ([#333](https://github.com/cds-snc/cds-superset/issues/333)) ([2309cb5](https://github.com/cds-snc/cds-superset/commit/2309cb5e35897eead96c96bb63fde001c31ca74b))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#344](https://github.com/cds-snc/cds-superset/issues/344)) ([39b1719](https://github.com/cds-snc/cds-superset/commit/39b1719625b354ed1b3c168e851738bf971237f9))
* **deps:** update all non-major github action dependencies ([#342](https://github.com/cds-snc/cds-superset/issues/342)) ([8ac71ce](https://github.com/cds-snc/cds-superset/commit/8ac71ce76376e6d685fd868bad829cc830a58972))
* remove the SupersetAthenaReal-all role ([#338](https://github.com/cds-snc/cds-superset/issues/338)) ([79488e9](https://github.com/cds-snc/cds-superset/commit/79488e96eef859b3b1c3a84fb7879b23af5bf14d))

## [2.9.3](https://github.com/cds-snc/cds-superset/compare/v2.9.2...v2.9.3) (2025-03-11)


### Bug Fixes

* add warning CloudWatch alarm ([#331](https://github.com/cds-snc/cds-superset/issues/331)) ([8eaccd6](https://github.com/cds-snc/cds-superset/commit/8eaccd693f8941f7937411fb7f1c101a665cf38e))


### Miscellaneous Chores

* synced local '.github/workflows/ossf-scorecard.yml' with remote 'tools/sre_file_sync/ossf-scorecard.yml' ([#330](https://github.com/cds-snc/cds-superset/issues/330)) ([dcb6714](https://github.com/cds-snc/cds-superset/commit/dcb6714c37c322d9ea558b943ad6776b9c03b813))

## [2.9.2](https://github.com/cds-snc/cds-superset/compare/v2.9.1...v2.9.2) (2025-03-10)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#328](https://github.com/cds-snc/cds-superset/issues/328)) ([a1c0c69](https://github.com/cds-snc/cds-superset/commit/a1c0c692ad9121604b00eeeb447679900bb7903c))
* **deps:** update all non-major github action dependencies ([#325](https://github.com/cds-snc/cds-superset/issues/325)) ([f7a4b0d](https://github.com/cds-snc/cds-superset/commit/f7a4b0dc3b003c0b755b1ace4adc4f3692be1433))
* **deps:** update dependency authlib to v1.5.1 ([#327](https://github.com/cds-snc/cds-superset/issues/327)) ([f1de414](https://github.com/cds-snc/cds-superset/commit/f1de414dce15b76546e46561849c39283be58ee3))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.3.1 ([#326](https://github.com/cds-snc/cds-superset/issues/326)) ([0a29649](https://github.com/cds-snc/cds-superset/commit/0a29649d5e0f844685cafa4246fe7585c1563708))

## [2.9.1](https://github.com/cds-snc/cds-superset/compare/v2.9.0...v2.9.1) (2025-03-06)


### Bug Fixes

* update CA geo restriction with Upptime header ([#323](https://github.com/cds-snc/cds-superset/issues/323)) ([26247a2](https://github.com/cds-snc/cds-superset/commit/26247a2055b928f238c17295d4d21653dac062c2))

## [2.9.0](https://github.com/cds-snc/cds-superset/compare/v2.8.1...v2.9.0) (2025-03-05)


### Features

* add a WAF rule to only allow Canadian IP addresses ([#321](https://github.com/cds-snc/cds-superset/issues/321)) ([30cb4e8](https://github.com/cds-snc/cds-superset/commit/30cb4e864608c6b14e209a72deeef341bda879ea))

## [2.8.1](https://github.com/cds-snc/cds-superset/compare/v2.8.0...v2.8.1) (2025-03-03)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#319](https://github.com/cds-snc/cds-superset/issues/319)) ([9d6f045](https://github.com/cds-snc/cds-superset/commit/9d6f04554efc37f9f0936ed6c918c3ff3438536d))
* **deps:** update all non-major github action dependencies ([#318](https://github.com/cds-snc/cds-superset/issues/318)) ([0eec38d](https://github.com/cds-snc/cds-superset/commit/0eec38de14e53ea135d403c8d3374db3be82bbea))

## [2.8.0](https://github.com/cds-snc/cds-superset/compare/v2.7.1...v2.8.0) (2025-02-26)


### Features

* add SNS alarm topics in us-east-1 ([#315](https://github.com/cds-snc/cds-superset/issues/315)) ([1546356](https://github.com/cds-snc/cds-superset/commit/154635646994bad98305462247d577307c7c15dc))


### Bug Fixes

* always use latest ECS task definition ([#317](https://github.com/cds-snc/cds-superset/issues/317)) ([4b98be2](https://github.com/cds-snc/cds-superset/commit/4b98be27d5e9d5a45c42795a16f988c281d633d3))


### Miscellaneous Chores

* synced file(s) with cds-snc/site-reliability-engineering ([#314](https://github.com/cds-snc/cds-superset/issues/314)) ([418f481](https://github.com/cds-snc/cds-superset/commit/418f481ccda551d181f26c375b495f80e1af03d5))

## [2.7.1](https://github.com/cds-snc/cds-superset/compare/v2.7.0...v2.7.1) (2025-02-24)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#312](https://github.com/cds-snc/cds-superset/issues/312)) ([0972759](https://github.com/cds-snc/cds-superset/commit/09727596cfefb9feca8e7c90a03a4cc968383d13))
* **deps:** update actions/create-github-app-token action to v1.11.5 ([#309](https://github.com/cds-snc/cds-superset/issues/309)) ([d00aaca](https://github.com/cds-snc/cds-superset/commit/d00aaca9fe668d0e3c7a229fd2c5538e13bffc25))
* **deps:** update dependency flake8 to v7.1.2 ([#311](https://github.com/cds-snc/cds-superset/issues/311)) ([b2c654c](https://github.com/cds-snc/cds-superset/commit/b2c654c6b22293da00347b5bd3a3f5da315e3dca))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.3.0 ([#310](https://github.com/cds-snc/cds-superset/issues/310)) ([6e24a83](https://github.com/cds-snc/cds-superset/commit/6e24a839970a8f52dc61d5f7ca8bbc5119d994f0))

## [2.7.0](https://github.com/cds-snc/cds-superset/compare/v2.6.0...v2.7.0) (2025-02-18)


### Features

* add salesforces transformed db ([#304](https://github.com/cds-snc/cds-superset/issues/304)) ([d64a66d](https://github.com/cds-snc/cds-superset/commit/d64a66d852d5d9babe7acd1b8900a56b70dfdd24))


### Miscellaneous Chores

* **deps:** update all non-major github action dependencies ([#308](https://github.com/cds-snc/cds-superset/issues/308)) ([28b2f14](https://github.com/cds-snc/cds-superset/commit/28b2f14f9aaaf06e9e5c038f40f66f5157a61f8e))
* suppress user query error ([#306](https://github.com/cds-snc/cds-superset/issues/306)) ([7f48055](https://github.com/cds-snc/cds-superset/commit/7f4805542405e86739f7f0bafca640ff5d3f8cb3))
* suppress user query errors ([#307](https://github.com/cds-snc/cds-superset/issues/307)) ([579ef9e](https://github.com/cds-snc/cds-superset/commit/579ef9efcfa924d13c49b64b4420da6ad98a90d8))

## [2.6.0](https://github.com/cds-snc/cds-superset/compare/v2.5.4...v2.6.0) (2025-02-11)


### Features

* add startup database integration tests ([#296](https://github.com/cds-snc/cds-superset/issues/296)) ([d5c61ea](https://github.com/cds-snc/cds-superset/commit/d5c61ea0daee2a133ec07cb3c0b66d2004c13bbd))
* update branding to use CDS logo ([#303](https://github.com/cds-snc/cds-superset/issues/303)) ([7e26445](https://github.com/cds-snc/cds-superset/commit/7e26445fca72fa56b980135a291892e32a9e7bad))


### Bug Fixes

* integration tests for impersonation databases ([#297](https://github.com/cds-snc/cds-superset/issues/297)) ([e8b1408](https://github.com/cds-snc/cds-superset/commit/e8b1408f31bf74b1052d14dffda5181258f9852f))


### Miscellaneous Chores

* **deps:** lock file maintenance ([#302](https://github.com/cds-snc/cds-superset/issues/302)) ([88eacb0](https://github.com/cds-snc/cds-superset/commit/88eacb04711282e3e9ce1db7e6d9884a8dcf7eca))
* **deps:** update all non-major github action dependencies ([#299](https://github.com/cds-snc/cds-superset/issues/299)) ([8eb27b5](https://github.com/cds-snc/cds-superset/commit/8eb27b55afe7f5c2886afba8586a7340dad18309))
* **deps:** update dependency authlib to v1.4.1 ([#300](https://github.com/cds-snc/cds-superset/issues/300)) ([8644f56](https://github.com/cds-snc/cds-superset/commit/8644f568c4db1dfe238e7ad333d72a0092a2f37a))
* **deps:** update dependency black to v25 ([#298](https://github.com/cds-snc/cds-superset/issues/298)) ([fb335b1](https://github.com/cds-snc/cds-superset/commit/fb335b154a0adb952f9beff9496bdf98de1e10a1))
* **deps:** update github/codeql-action action to v3.28.5 ([#294](https://github.com/cds-snc/cds-superset/issues/294)) ([10539be](https://github.com/cds-snc/cds-superset/commit/10539bed5afebcf4d1db1edf978abbb432825dbf))
* synced file(s) with cds-snc/site-reliability-engineering ([#301](https://github.com/cds-snc/cds-superset/issues/301)) ([39969de](https://github.com/cds-snc/cds-superset/commit/39969de9bb686d6a8e6229640d07bbf8236f7820))

## [2.5.4](https://github.com/cds-snc/cds-superset/compare/v2.5.3...v2.5.4) (2025-01-27)


### Bug Fixes

* add missing `explore` permissions to ReadOnly role ([#293](https://github.com/cds-snc/cds-superset/issues/293)) ([c7785c0](https://github.com/cds-snc/cds-superset/commit/c7785c02e28fc69eea23e45a7191b6315b66ce9f))
* switch language translation flags ([#290](https://github.com/cds-snc/cds-superset/issues/290)) ([8e5b891](https://github.com/cds-snc/cds-superset/commit/8e5b8916ac8a42acd0ee1e821369a06223f14d25))


### Miscellaneous Chores

* **deps:** update aws-actions/amazon-ecs-render-task-definition action to v1.6.2 ([#291](https://github.com/cds-snc/cds-superset/issues/291)) ([ad5fa98](https://github.com/cds-snc/cds-superset/commit/ad5fa986112022757b251dd34cf25837e3872496))

## [2.5.3](https://github.com/cds-snc/cds-superset/compare/v2.5.2...v2.5.3) (2025-01-24)


### Bug Fixes

* combine `Gamma` permissions with `ReadOnly` ([#288](https://github.com/cds-snc/cds-superset/issues/288)) ([2072d59](https://github.com/cds-snc/cds-superset/commit/2072d59f7fa60d015a56b856bbb573b10246535b))

## [2.5.2](https://github.com/cds-snc/cds-superset/compare/v2.5.1...v2.5.2) (2025-01-24)


### Bug Fixes

* increase rate limit and block IP set ([#286](https://github.com/cds-snc/cds-superset/issues/286)) ([d02b5e1](https://github.com/cds-snc/cds-superset/commit/d02b5e198d2ab0f1d709c8087808c5cd176366b0))

## [2.5.1](https://github.com/cds-snc/cds-superset/compare/v2.5.0...v2.5.1) (2025-01-23)


### Bug Fixes

* allow API requests for large dashboards ([#285](https://github.com/cds-snc/cds-superset/issues/285)) ([98fabe3](https://github.com/cds-snc/cds-superset/commit/98fabe3f520d9e9f430c7a24b123127b4daef73a))


### Miscellaneous Chores

* add Platform / Support database export ([#283](https://github.com/cds-snc/cds-superset/issues/283)) ([390ea2a](https://github.com/cds-snc/cds-superset/commit/390ea2ae29a964ced296be1ae1183c95348bfa28))

## [2.5.0](https://github.com/cds-snc/cds-superset/compare/v2.4.2...v2.5.0) (2025-01-23)


### Features

* grant Staging access to Freshdesk dataset ([#279](https://github.com/cds-snc/cds-superset/issues/279)) ([e5d0a08](https://github.com/cds-snc/cds-superset/commit/e5d0a08c677f827fb5f4733cbe9cf2ba29ea3637))
* onboard Freshdesk dataset to prod ([#281](https://github.com/cds-snc/cds-superset/issues/281)) ([3f51f24](https://github.com/cds-snc/cds-superset/commit/3f51f24d02111c7c69c9d0e4cdde575b5352314f))


### Miscellaneous Chores

* follow Terragrunt naming convention ([#282](https://github.com/cds-snc/cds-superset/issues/282)) ([000a1fa](https://github.com/cds-snc/cds-superset/commit/000a1fa1252486f16939b30cb9ab942dd98152d6))

## [2.4.2](https://github.com/cds-snc/cds-superset/compare/v2.4.1...v2.4.2) (2025-01-20)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#278](https://github.com/cds-snc/cds-superset/issues/278)) ([f274d87](https://github.com/cds-snc/cds-superset/commit/f274d877c9d6b8c0c0355bf21358819bc26eddeb))
* **deps:** update github/codeql-action action to v3.28.1 ([#276](https://github.com/cds-snc/cds-superset/issues/276)) ([c202dce](https://github.com/cds-snc/cds-superset/commit/c202dce0114943e7ce26e0e11e0848f6ed5a998e))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.2.2 ([#277](https://github.com/cds-snc/cds-superset/issues/277)) ([41532e8](https://github.com/cds-snc/cds-superset/commit/41532e8187d67c06586b3c8a4b23aa7d08d85f2d))
* Enable bilingual feature ([#274](https://github.com/cds-snc/cds-superset/issues/274)) ([2da58cd](https://github.com/cds-snc/cds-superset/commit/2da58cd56a39fc9873ac69a63459e6ebf8720eb5))

## [2.4.1](https://github.com/cds-snc/cds-superset/compare/v2.4.0...v2.4.1) (2025-01-13)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#273](https://github.com/cds-snc/cds-superset/issues/273)) ([3fb787b](https://github.com/cds-snc/cds-superset/commit/3fb787bdf3127f86f38cc56046a92965311da6d1))
* suppress AccessDenied DB errors ([#270](https://github.com/cds-snc/cds-superset/issues/270)) ([e5131b6](https://github.com/cds-snc/cds-superset/commit/e5131b6269ec08829354bd27d2fca277e0d7a116))
* suppress user generated error ([#272](https://github.com/cds-snc/cds-superset/issues/272)) ([e2ef8ca](https://github.com/cds-snc/cds-superset/commit/e2ef8cad2a38ce9b1ddd1308e69ea936f96ea63b))

## [2.4.0](https://github.com/cds-snc/cds-superset/compare/v2.3.0...v2.4.0) (2025-01-09)


### Features

* Superset IAM role that can read all databases ([#269](https://github.com/cds-snc/cds-superset/issues/269)) ([0bdba47](https://github.com/cds-snc/cds-superset/commit/0bdba47a0553f033775a051dba6518d490b33c66))


### Bug Fixes

* remove suppress of generic DB errors ([#268](https://github.com/cds-snc/cds-superset/issues/268)) ([0646e07](https://github.com/cds-snc/cds-superset/commit/0646e070e19b03e84c094b6fd3bd22344ff23290))


### Miscellaneous Chores

* synced file(s) with cds-snc/site-reliability-engineering ([#265](https://github.com/cds-snc/cds-superset/issues/265)) ([1b922fb](https://github.com/cds-snc/cds-superset/commit/1b922fb115612f5bb0344b2519dc1ac3c3d3ddbf))
* update Operations / AWS DB export ([#267](https://github.com/cds-snc/cds-superset/issues/267)) ([5971342](https://github.com/cds-snc/cds-superset/commit/5971342fc34ab0f40e3fd3662f3fe61f9ef9cc0d))

## [2.3.0](https://github.com/cds-snc/cds-superset/compare/v2.2.2...v2.3.0) (2025-01-08)


### Features

* create IAM role per Glue database ([#262](https://github.com/cds-snc/cds-superset/issues/262)) ([5e6f610](https://github.com/cds-snc/cds-superset/commit/5e6f61012d98089d790f2e7d5849180d4eb5b549))


### Bug Fixes

* non-alpha characters in IAM policy sid ([#264](https://github.com/cds-snc/cds-superset/issues/264)) ([d78a10e](https://github.com/cds-snc/cds-superset/commit/d78a10e152b0a7b48516c89d91cbf038cc2e2d91))

## [2.2.2](https://github.com/cds-snc/cds-superset/compare/v2.2.1...v2.2.2) (2025-01-07)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#258](https://github.com/cds-snc/cds-superset/issues/258)) ([cf9d1d9](https://github.com/cds-snc/cds-superset/commit/cf9d1d93002fec5db34baf681fdef264b2c5e01b))
* **deps:** update all minor dependencies ([#261](https://github.com/cds-snc/cds-superset/issues/261)) ([50fb0c6](https://github.com/cds-snc/cds-superset/commit/50fb0c6866b1bbd51508293ae6a107b6b70af505))
* **deps:** update all non-major github action dependencies ([#260](https://github.com/cds-snc/cds-superset/issues/260)) ([f6c7952](https://github.com/cds-snc/cds-superset/commit/f6c7952904bf60ddcccb768cbe8c28b643385271))
* **deps:** update dependency redis to v5 ([#248](https://github.com/cds-snc/cds-superset/issues/248)) ([beb977c](https://github.com/cds-snc/cds-superset/commit/beb977cdd545829518b9e985ab16dd43c3baef20))
* **deps:** update github/codeql-action action to v3.27.9 ([#256](https://github.com/cds-snc/cds-superset/issues/256)) ([45e3bcd](https://github.com/cds-snc/cds-superset/commit/45e3bcd9d3fb16fb37b81a4f1ff1ff0b39478f90))
* **deps:** update terraform github.com/cds-snc/terraform-modules to v10.2.1 ([#257](https://github.com/cds-snc/cds-superset/issues/257)) ([1c5f80b](https://github.com/cds-snc/cds-superset/commit/1c5f80bc8a2a6957068606326282b71d6e443ed0))

## [2.2.1](https://github.com/cds-snc/cds-superset/compare/v2.2.0...v2.2.1) (2024-12-20)


### Bug Fixes

* stop WAF from blocking dashboard saves ([#253](https://github.com/cds-snc/cds-superset/issues/253)) ([8f3ea74](https://github.com/cds-snc/cds-superset/commit/8f3ea743c11ade8bfc2e8ebed70b4246ff39ec8f))

## [2.2.0](https://github.com/cds-snc/cds-superset/compare/v2.1.0...v2.2.0) (2024-12-20)


### Features

* enable Jinja templating in queries ([#252](https://github.com/cds-snc/cds-superset/issues/252)) ([45c9fe3](https://github.com/cds-snc/cds-superset/commit/45c9fe3c14eefd29b41beef602697e28431cd9ab))

## [2.1.0](https://github.com/cds-snc/cds-superset/compare/v2.0.2...v2.1.0) (2024-12-19)


### Features

* staging access to GC Forms form test data ([#249](https://github.com/cds-snc/cds-superset/issues/249)) ([4991896](https://github.com/cds-snc/cds-superset/commit/4991896ddd5479ba036050466e2e4e12af9f535d))


### Miscellaneous Chores

* suppress user query CloudWatch alarms ([#251](https://github.com/cds-snc/cds-superset/issues/251)) ([2a132e4](https://github.com/cds-snc/cds-superset/commit/2a132e45a4dbd38b2ea4579ac0c923262ee9b6f0))

## [2.0.2](https://github.com/cds-snc/cds-superset/compare/v2.0.1...v2.0.2) (2024-12-18)


### Bug Fixes

* remove SBOM generate for prod release ([#245](https://github.com/cds-snc/cds-superset/issues/245)) ([f060b1b](https://github.com/cds-snc/cds-superset/commit/f060b1b2989aae29f389910c11ada354271de8be))


### Miscellaneous Chores

* suppress DML not allowed CloudWatch errors ([#244](https://github.com/cds-snc/cds-superset/issues/244)) ([c84ccda](https://github.com/cds-snc/cds-superset/commit/c84ccda705d6e279404fce3e0b2c83702a906654))
* update to latest Terraform and use lockfile ([#247](https://github.com/cds-snc/cds-superset/issues/247)) ([387bf47](https://github.com/cds-snc/cds-superset/commit/387bf4720ca19de1cd0e3af2d427ce187910d54a))

## [2.0.1](https://github.com/cds-snc/cds-superset/compare/v2.0.0...v2.0.1) (2024-12-16)


### Miscellaneous Chores

* **deps:** lock file maintenance ([#242](https://github.com/cds-snc/cds-superset/issues/242)) ([30ee982](https://github.com/cds-snc/cds-superset/commit/30ee982e8df08d6250daf9882644cf8bcb5d80d1))
* **deps:** update all non-major github action dependencies ([#241](https://github.com/cds-snc/cds-superset/issues/241)) ([bc349fc](https://github.com/cds-snc/cds-superset/commit/bc349fcb05ab537d454a3b156736908e0408039c))
* **deps:** update mcr.microsoft.com/devcontainers/base:bullseye docker digest to f485b76 ([#240](https://github.com/cds-snc/cds-superset/issues/240)) ([517bf38](https://github.com/cds-snc/cds-superset/commit/517bf38628758fe15c010cdaae9b859cc142eebf))

## [2.0.0](https://github.com/cds-snc/cds-superset/compare/v1.1.1...v2.0.0) (2024-12-11)


### ⚠ BREAKING CHANGES

* switch to Aurora Serverless database ([#238](https://github.com/cds-snc/cds-superset/issues/238))

### Features

* switch to Aurora Serverless database ([#238](https://github.com/cds-snc/cds-superset/issues/238)) ([3c18c59](https://github.com/cds-snc/cds-superset/commit/3c18c5995b5e5d9ab8d3a8c1a0b9536563ceec44))

## [1.1.1](https://github.com/cds-snc/cds-superset/compare/v1.1.0...v1.1.1) (2024-12-11)


### Bug Fixes

* release please to trigger release for chore commits ([#236](https://github.com/cds-snc/cds-superset/issues/236)) ([0e0b16e](https://github.com/cds-snc/cds-superset/commit/0e0b16e5fbe0710f65ef97467e76078349fa9cec))


### Miscellaneous Chores

* **deps:** update dependency pyathena to v3 ([#235](https://github.com/cds-snc/cds-superset/issues/235)) ([35f546f](https://github.com/cds-snc/cds-superset/commit/35f546ff2fbf89c2e7c08e562ddfa54c556348f2))

## [1.1.0](https://github.com/cds-snc/cds-superset/compare/v1.0.1...v1.1.0) (2024-12-11)


### Features

* add an OIDC role that can perform prod releases ([#233](https://github.com/cds-snc/cds-superset/issues/233)) ([6f9e74c](https://github.com/cds-snc/cds-superset/commit/6f9e74c6bd2f1e2e2d7c9f2b2f12084b5ff0cccd))
* split Staging and Prod deploy workflows ([#232](https://github.com/cds-snc/cds-superset/issues/232)) ([722486a](https://github.com/cds-snc/cds-superset/commit/722486a407782deac6982fb108bb9668a76046d1))

## [1.0.1](https://github.com/cds-snc/cds-superset/compare/v1.0.0...v1.0.1) (2024-12-10)


### Bug Fixes

* switch prod URL to superset.cds-snc.ca ([#228](https://github.com/cds-snc/cds-superset/issues/228)) ([1d3b1cd](https://github.com/cds-snc/cds-superset/commit/1d3b1cd461a1d94eae32fb2a7300ef2e9e18cdc8))

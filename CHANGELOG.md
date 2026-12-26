# Changelog

All notable changes to this project are documented in this file.

## [0.23.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.23.0...v0.23.1) (2026-12-26)


### Documentation

* refresh the generated DCC Buddy host matrix pointer ([#141](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/141)) ([7dcccfd](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/7dcccfdd558be19bbca24aa2ec8f056c6543c029))

## [0.23.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.22.1...v0.23.0) (2026-12-18)


### Features

* add bounded Gaussian splat import and camera preview skill ([724deb7](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/724deb7fccae50b5c377bcdd0d0758e23d89ffff))

## [0.22.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.22.0...v0.22.1) (2026-12-14)


### Bug Fixes

* **install:** preserve venv symlink path for --python interpreter ([662c81d](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/662c81d9876c5dd76c908cd24a5cc046ec9986c0))

## [0.22.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.21.1...v0.22.0) (2026-12-12)


### Features

* refresh DCC Buddy branding for Nuke ([8ef4fc7](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/8ef4fc7aae1f32dc41a91c40ce0ed84850e3618c))
* refresh DCC Buddy branding for Nuke ([af9dbe0](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/af9dbe04658d48268dee1a3311ae1bc93ef08a80))


### Documentation

* refresh Nuke agent CLI guidance ([0e725fa](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/0e725facbfb93de7d5d46cd660223d66cc30c8d6))
* refresh Nuke agent CLI guidance ([df0d1be](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/df0d1bec9d22797bc301eefad26f3be4324753d5))

## [0.21.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.21.0...v0.21.1) (2026-12-04)


### Documentation

* align CLI guidance and raise Core floor to 0.22.2 ([1caf431](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1caf431e9699fdc2802b567ffdd4a6eaf737c081))
* align CLI guidance and raise Core floor to 0.22.2 ([37deb13](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/37deb13b6829c4f18045d4b8af15d8ccead83a8e))
* refresh the generated DCC-MCP host matrix pointer ([#128](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/128)) ([76a7113](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/76a711322b55d738dbca2e8dab0650c0c10b1d2d))

## [0.21.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.20.4...v0.21.0) (2026-11-12)


### Features

* **diagnostics:** report install dependencies, execution sources and verified frame outputs ([#124](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/124)) ([2fe4841](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/2fe4841fac8561b61dbe34f963c340719da1f78d))

## [0.20.4](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.20.3...v0.20.4) (2026-11-10)


### Bug Fixes

* avoid false scene_changed_since_snapshot on MOV pixel-format enums ([74ef57f](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/74ef57fb6e6d6d53978c04c432a47c4ae20c8a1b))
* **ci:** pin Python 3.9 test job to ubuntu-22.04 runner ([ec0c831](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/ec0c831a342f2bd2fe16a704d88d25ba907ff7c4))

## [0.20.3](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.20.2...v0.20.3) (2026-10-30)


### Bug Fixes

* resolve Windows case mismatch in used-frame dependencies and locate scene-change drift ([39f6e2c](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/39f6e2c1ad0c718de76907f77e016fcf848dbc32))

## [0.20.2](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.20.1...v0.20.2) (2026-10-27)


### Bug Fixes

* save current Nuke scripts without overwrite prompts ([a519661](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/a51966109d43be8ac08af20ae4d867d0e3f30619))
* tolerate Root dependency rows in used-frame collection ([0c8c490](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/0c8c49022ffaf59d2648e2063cf2ed8ee8090227))


### Documentation

* refresh the generated DCC-MCP host matrix pointer ([9c5659b](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/9c5659bb2da333dc71097fdfa29bf413f443c98f))

## [0.20.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.20.0...v0.20.1) (2026-10-24)


### Bug Fixes

* preserve cold dependency query state and errors ([2d921fd](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/2d921fde6d8af4bda42043e155d95abe01be21b4))
* preserve responsive used-frame collection ([8274419](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/82744196a501f713ebb7ebadbb7576529365fb52))
* preserve script integrity across line endings ([932c3be](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/932c3be7dcb26b75b7919235b175e63c157a4a8c))
* split used dependency queries and report omitted Reads ([271a4f5](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/271a4f5a9eb8c9f71ad7fa06b25612e8e5fe0f3c))
* validate materialized script bytes before newline normalization ([660cb6d](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/660cb6d1967b9ca2094d492d7f4b84e8862d523a))

## [0.20.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.19.1...v0.20.0) (2026-10-24)


### Features

* distinguish Nuke family capability evidence ([6859220](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/6859220f76b1d4ffa0ba5076e718b9b9c74287b2))


### Bug Fixes

* keep runtime capability probes passive ([3614720](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/36147207f3a6fbfb8154d6a72025268d3f933ee6))

## [0.19.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.19.0...v0.19.1) (2026-10-23)


### Bug Fixes

* exclude static empty knobs from path limits ([#106](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/106)) ([e5948a9](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/e5948a911bbddf5d9a351c03342253c15ddbc4b5))
* keep collection filesystem work off the host thread ([#107](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/107)) ([1cd7166](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1cd7166074ab2ef9482482b1b798b5f6f9864844))
* respect Read boundary modes in input health ([#105](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/105)) ([bb3159e](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/bb3159eccf50bf990c8fd1a429d7907f467ef20c))

## [0.19.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.18.0...v0.19.0) (2026-10-23)


### Features

* add bounded AIR workflows and reliable UI control ([#98](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/98)) ([483884f](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/483884f81b85ef87b3512244367c40b6009b8717))


### Bug Fixes

* describe asynchronous AIR job receipts ([#101](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/101)) ([7fffad1](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/7fffad1f66566f55f7fd0e10d870e687bafffc00))

## [0.18.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.17.0...v0.18.0) (2026-10-23)


### Features

* add scoped native node layout ([#96](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/96)) ([6e3aa20](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/6e3aa20149de5c36b11b186bac8c139af9ae6b5a))
* inspect plugins and harden Gizmo loading ([#97](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/97)) ([3241a57](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/3241a577b0861090c2f4dbed7c4dcf0a9fbce985))


### Bug Fixes

* match Nuke 17 embedded Python runtime ([#94](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/94)) ([b892551](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/b892551750d0ccbf376eb882d5d0ca62f48b9107))

## [0.17.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.16.3...v0.17.0) (2026-10-23)


### Features

* add transactional file path management ([#89](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/89)) ([ad4408f](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/ad4408f4ada3f96c916590eb02fa56ed4a2dbf73))
* audit Nuke input health ([#93](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/93)) ([80b0e4b](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/80b0e4bb16fb5786e6b6714d9ebd127d525a0cfb))
* collect scripts with bounded dependency packages ([#92](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/92)) ([405417f](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/405417fd528ee94bf8b3b3a0ebf30145fa41eb1b))
* render bounded node previews ([#90](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/90)) ([cbac5b0](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/cbac5b0c6662ba1ea594ca49c9f502ff77295e45))


### Bug Fixes

* **color:** resolve OCIO config on Nuke 17 and strip enum menu labels ([c95e1a2](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/c95e1a29434b9b18b8cbc14e0b89a6334d967140))
* preserve existing graphs in layered composites ([#91](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/91)) ([f69f767](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/f69f767dc7ec5575af2046b5f44f72503381b1bf))
* reject autosave recovery before opening scripts ([#88](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/88)) ([b302c63](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/b302c6374aa1fd8f23b1354c3e5b0c1f12246d66))

## [0.16.3](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.16.2...v0.16.3) (2026-10-21)


### Bug Fixes

* bound omitted_knobs for max_knobs_per_node truncation ([b9e3594](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/b9e3594b9f8ef9801244698f275c7a3a6eca3217))

## [0.16.2](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.16.1...v0.16.2) (2026-10-10)


### Bug Fixes

* support the real Nuke host API for node creation and host flavor ([935a4f2](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/935a4f2dfe24b35f82fbb4db74bbf1f8c1f78df8))


### Documentation

* **readme:** add the generated DCC-MCP host matrix pointer ([#70](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/70)) ([501fe16](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/501fe165e38277eea8cd889c457045098e8bc985))
* refresh the generated DCC-MCP host matrix pointer ([81a75f6](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/81a75f668edee791d3c9a67b11741291c35a0e00))

## [0.16.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.16.0...v0.16.1) (2026-09-24)


### Bug Fixes

* **install:** follow a non-positive schema const instead of rejecting it ([#66](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/66)) ([dc8869b](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/dc8869bc4abd72be3c835774807757b0858fa5f5))
* **install:** stop equating the report version with Core's schema artifact revision ([#64](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/64)) ([b2eee78](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/b2eee7846a0d485fa94515085363bfdd4b4c1279))
* **install:** walk to the schema const instead of chaining .get() ([cf29b9d](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/cf29b9d46db174756e2f6b1cecf2d0ca9729e487))
* stop host dispatcher when flavor setup fails ([#62](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/62)) ([ff1d634](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/ff1d634cf3e1c2dc7c8b21ed5af8d88d3bf1762f))

## [0.16.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.15.0...v0.16.0) (2026-09-21)


### Features

* detect Nuke host flavor and gate Nuke Studio skills ([119589b](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/119589b1ed23c09e3ca0e006b318c93bdf06bd1e))

## [0.15.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.14.1...v0.15.0) (2026-08-27)


### Features

* add verified Text2 label layout ([0bb3549](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/0bb35499eb5da841977832f2c782b81d67330ae2))


### Bug Fixes

* harden Text2 label mutations ([1b21a08](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1b21a08614718e3c8275a9843fa111458ef3dd3b))
* reject animated Text2 labels ([6c5c9de](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/6c5c9ded92d6e96257c1b62062bc380767b17fd6))
* validate Text2 knob probe states ([9769cbf](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/9769cbf16f56ba6865dd92864919c08da41f6bb1))
* validate Text2 numeric readback ([35a4005](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/35a4005d85ce1e2382115fc698d5bd50db85f636))

## [0.14.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.14.0...v0.14.1) (2026-08-26)


### Bug Fixes

* close release verification gaps ([71fba87](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/71fba8703b5dc7138d2824b49dfcfdbfe8cf38d1))
* harden release integrity ([57307be](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/57307beb3598e4bb5354e6125366222929a7e855))
* isolate authoritative release refs ([18d9af6](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/18d9af60979282f18917633e5d78cbda4d1e3b32))

## [0.14.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.13.2...v0.14.0) (2026-08-24)


### Features

* add bounded Nuke node graph CRUD ([082c408](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/082c40844e0283ea21781893e08731d2cfa6469e))
* add Nuke install lifecycle ([ef2d076](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/ef2d0768e3ad29df192bc094a1c599c63bddff56))
* add trusted Nuke scripting bridge ([69a431a](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/69a431a1f752ad37f00a89609103b13fb5fe0cce))

## [0.13.2](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.13.1...v0.13.2) (2026-07-19)


### Documentation

* align agent workflow and branding ([195dfab](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/195dfab00e1a37d0ca7ddd3d28e00718c0ac21b3))
* document CLI install and updates ([25ebcbf](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/25ebcbf36cac8727da13afc7620c3125d1f84ad6))
* refresh Houdini AOV compositing showcase ([#44](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/44)) ([7060bbd](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/7060bbd9ed789a5991231a3b51231109f9bc5542))
* showcase automated Houdini AOV compositing ([#41](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/41)) ([c50a98c](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/c50a98ce1e06e839746be82a5bf75ef66452bf79))

## [0.13.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.13.0...v0.13.1) (2026-07-17)


### Bug Fixes

* make Gizmo publishing fail closed ([#39](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/39)) ([1273266](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1273266ea5288dd3aa87f9e57cf2b1af5e7ecec1))

## [0.13.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.12.2...v0.13.0) (2026-07-17)


### Features

* add bounded Nuke channel statistics ([#37](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/37)) ([2bec78c](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/2bec78cf282323d13105a2c7e68307e9b109ff2e))

## [0.12.2](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.12.1...v0.12.2) (2026-07-17)


### Bug Fixes

* restore script loading and Gizmo inspection ([#35](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/35)) ([2cbbf61](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/2cbbf611ce9ea80299cbcaad8eca538bae78ffec))

## [0.12.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.12.0...v0.12.1) (2026-07-17)


### Bug Fixes

* align Gizmo packaging with Nuke knob and copy APIs ([#33](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/33)) ([fff4511](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/fff4511b7add5d645021d81fee00b291e315446b))

## [0.12.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.11.0...v0.12.0) (2026-07-17)


### Features

* add registered Gizmo contract tools ([#31](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/31)) ([b8ee230](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/b8ee230455f62994ccd41607aa7952ae695ad219))

## [0.11.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.10.1...v0.11.0) (2026-07-17)


### Features

* add bounded material albedo fill ([#29](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/29)) ([5a12bcc](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/5a12bccab1d0e0609b9c916271b9f3071be31de1))

## [0.10.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.10.0...v0.10.1) (2026-07-17)


### Bug Fixes

* tolerate Qt teardown during Nuke shutdown ([#27](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/27)) ([76c3af7](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/76c3af726551c0fe80fc7a4fa29a1eb466a2430c))

## [0.10.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.9.0...v0.10.0) (2026-07-17)


### Features

* add Cryptomatte-scoped material adjustments ([#25](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/25)) ([a18707c](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/a18707cf8732e47c2e40b092d89a7ea91af3765e))

## [0.9.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.8.0...v0.9.0) (2026-07-17)


### Features

* add reusable Nuke Gizmo assets ([#23](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/23)) ([ac8c341](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/ac8c34164b2a5bd5982f047d9f530b7bba0a9c13))

## [0.8.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.7.0...v0.8.0) (2026-07-17)


### Features

* add typed Nuke script loading ([#20](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/20)) ([0f26c51](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/0f26c513b1b2c5c24c733c682b7ddaaadb4744ac))
* support subtractive layered composites ([#21](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/21)) ([3e4bb81](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/3e4bb8140758d3fa89dc5f045fa0ecb8114070bf))

## [0.7.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.6.0...v0.7.0) (2026-07-16)


### Features

* lay out layered comp nodes deterministically ([#17](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/17)) ([1fc930d](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1fc930d9930bc582f85a6076cc712a88c4023d45))


### Bug Fixes

* use OS-assigned MCP instance ports ([#16](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/16)) ([0170739](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/01707395edb973bd99f6df3b73b4c4a550bf4050))

## [0.6.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.5.0...v0.6.0) (2026-07-16)


### Features

* inspect Nuke Read channels ([#14](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/14)) ([3db26da](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/3db26da442ebe5852d1eb28faa80b6acf51ce0f3))

## [0.5.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.4.1...v0.5.0) (2026-07-16)


### Features

* support multilayer EXR composites ([#11](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/11)) ([af82041](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/af82041e85e86072c957ad7dafcf427834ab6ee8))


### Bug Fixes

* return render validation errors safely ([#13](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/13)) ([8a770d6](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/8a770d632d1a610003f81456e497b92ea91d00d2))

## [0.4.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.4.0...v0.4.1) (2026-07-16)


### Bug Fixes

* isolate Nuke menu registration failures ([#9](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/9)) ([4bcd8e4](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/4bcd8e4bc017fb9d5199b8bc7548fae3615cbb2e))

## [0.4.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.3.1...v0.4.0) (2026-07-16)


### Features

* add bounded layer adjustments to Nuke composites ([#6](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/6)) ([c1bae24](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/c1bae2489bb9cb964f9a437d05c5743354a00b96))
* install Nuke lifecycle menu automatically ([#7](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/7)) ([82b9f55](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/82b9f5534b0e7cc422d3171ff9b6246c46a63829))

## [0.3.1](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.3.0...v0.3.1) (2026-07-14)


### Bug Fixes

* apply frame ranges to layered reads ([#4](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/4)) ([6ea4769](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/6ea47695554f717f19f8018a9dbf3c1888fd6b20))

## [0.3.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.2.0...v0.3.0) (2026-07-14)


### Features

* add layered Nuke compositing ([#2](https://github.com/dcc-mcp/dcc-mcp-nuke/issues/2)) ([178d16b](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/178d16bd354649af823124cfc49391fe1ccb422c))

## [0.2.0](https://github.com/dcc-mcp/dcc-mcp-nuke/compare/v0.1.0...v0.2.0) (2026-07-13)


### Features

* add Nuke MCP adapter ([1ff27dd](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1ff27dd43a6031e754de5a1de7b5372d126d2fe3))


### Bug Fixes

* mark package version for release please ([1e31082](https://github.com/dcc-mcp/dcc-mcp-nuke/commit/1e310822ddeef3ac7e25c0594bd096485277e242))

## [0.1.0] - 2026-07-14

### Added

- Initial Nuke MCP adapter with typed script tools.

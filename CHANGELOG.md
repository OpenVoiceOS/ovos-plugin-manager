# Changelog

## [3.3.5a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.5a2) (2026-12-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.5a1...3.3.5a2)

**Closed issues:**

- GUIExtension.handle\_remove\_namespace drops the session of the close message [\#524](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/524)

**Merged pull requests:**

- docs: rewrite the README and add a docs folder [\#553](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/553) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.3.5a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.5a1) (2026-12-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.4a1...3.3.5a1)

## [3.3.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.4a1) (2026-12-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.3a2...3.3.4a1)

**Merged pull requests:**

- fix: a failed stream extraction no longer logs the URL [\#542](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/542) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: a factory fallback chain follows the chain, not the config keys [\#463](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/463) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.3.3a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.3a2) (2026-12-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.3a1...3.3.3a2)

**Merged pull requests:**

- docs: an observer reports PAUSED and RESUMED, also for its own verbs [\#541](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/541) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.3.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.3a1) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.2a1...3.3.3a1)

**Merged pull requests:**

- fix: StreamingTTSCallbacks reads play\_args from the TTS config [\#522](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/522) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.3.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.2a1) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.1a1...3.3.2a1)

## [3.3.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.1a1) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.3.0a1...3.3.1a1)

**Fixed bugs:**

- A host that calls play\(\) with no load\_track\(\) gets no stop-before-start protection after its first play [\#511](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/511)

**Merged pull requests:**

- fix: load\_plugin ignores whitespace around the plugin name [\#521](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/521) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix: play\(\) after a natural end opens a new play [\#520](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/520) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.3.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.3.0a1) (2026-12-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.5a1...3.3.0a1)

## [3.2.5a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.5a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.4a3...3.2.5a1)

**Merged pull requests:**

- fix: MediaBackend.report logs an exception of the host's reporter and does not raise it [\#518](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/518) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.4a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.4a3) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.4a2...3.2.4a3)

**Merged pull requests:**

- docs: a plugin holds no lock of its own across report\(\) [\#516](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/516) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.4a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.4a2) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.4a1...3.2.4a2)

**Closed issues:**

- MediaBackend: one stop\(\) that ends two tracks reports the second end as END\_OF\_MEDIA [\#513](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/513)

**Merged pull requests:**

- fix: each end of a stopped play reports STOPPED [\#514](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/514) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.4a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.3a1...3.2.4a1)

**Merged pull requests:**

- fix: a stop before the player confirms the start ends that play [\#510](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/510) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.3a1) (2026-12-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.2a2...3.2.3a1)

**Merged pull requests:**

- fix: no upper bound on our own packages [\#508](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/508) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.2a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.2a2) (2026-12-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.2a1...3.2.2a2)

**Merged pull requests:**

- test: patch find\_plugins where the OCP module binds it [\#506](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/506) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.2a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.1a1...3.2.2a1)

**Closed issues:**

- fix: TTS cache hits do not count toward persist\_thresh [\#501](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/501)

**Merged pull requests:**

- fix: count TTS cache hits toward persist\_thresh [\#504](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/504) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.1a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.0a3...3.2.1a1)

**Closed issues:**

- fix: find\_plugins never logs the Loaded plugin entry point debug line [\#494](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/494)
- fix: TTS cache persist\_thresh is reached after about half the requests [\#493](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/493)
- fix: create\_hotword raises AttributeError for an unknown hotword name [\#492](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/492)
- fix: load\_plugin\_configs raises AttributeError when the plugin has no config [\#491](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/491)

**Merged pull requests:**

- fix: four small bugs in config, wake words, TTS cache and find\_plugins \(\#491-\#494\) [\#499](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/499) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.0a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.0a3) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.0a2...3.2.0a3)

**Merged pull requests:**

- docs: timeless wording for the control panel api\_version [\#500](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/500) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- feat: ControlPanelPage template for opm.control\_panel.page [\#489](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/489) ([andlo](https://github.com/andlo))

## [3.2.0a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.0a2) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.2.0a1...3.2.0a2)

**Merged pull requests:**

- docs: remove a repeated statement about intent.lang [\#497](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/497) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.2.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.2.0a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.1.1a2...3.2.0a1)

**Merged pull requests:**

- feat: IntentHandlerMatch carries the utterance language [\#495](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/495) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.1.1a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.1.1a2) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.1.1a1...3.1.1a2)

**Merged pull requests:**

- refactor: shorter docstrings and simpler code [\#488](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/488) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.1.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.1.1a1) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.1.0a2...3.1.1a1)

**Merged pull requests:**

- chore: stop tracking uv.lock [\#484](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/484) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix\(media\): drop END\_OF\_MEDIA and ERROR reports without a uri [\#482](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/482) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- fix\(g2p\): return cumulative viseme end times from utterance2visemes [\#468](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/468) ([mikejgray](https://github.com/mikejgray))

## [3.1.0a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.1.0a2) (2026-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.1.0a1...3.1.0a2)

**Merged pull requests:**

- test: wuu is not offered a zh config [\#483](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/483) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.1.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.1.0a1) (2026-10-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.0.1a1...3.1.0a1)

**Merged pull requests:**

- feat: TextEmbedder.get\_embeddings\_batch [\#472](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/472) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.0.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.0.1a1) (2026-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/3.0.0a1...3.0.1a1)

**Merged pull requests:**

- fix: ToolBox answers the OVOS-TOOLS-1 call topic and tags each tool with its toolbox [\#470](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/470) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [3.0.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/3.0.0a1) (2026-10-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.12.5a1...3.0.0a1)

**Breaking changes:**

- feat!: MediaBackend v2 - plugins report events, the daemon owns all state emission [\#442](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/442) ([JarbasAl](https://github.com/JarbasAl))

**Merged pull requests:**

- chore\(ci\): drop the broken Dependabot config [\#455](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/455) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [2.12.5a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.12.5a1) (2026-09-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.12.4a1...2.12.5a1)

**Merged pull requests:**

- fix: stop rebinding speech\_recognition.AudioFile [\#457](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/457) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [2.12.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.12.4a1) (2026-09-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.12.3a1...2.12.4a1)

**Merged pull requests:**

- fix: guard media template seek, re-entry and the stop flag, add capability flags [\#453](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/453) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [2.12.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.12.3a1) (2026-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.12.2a1...2.12.3a1)

**Merged pull requests:**

- fix: report an unresolved config section once, not once per entry [\#450](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/450) ([JarbasAl](https://github.com/JarbasAl))

## [2.12.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.12.2a1) (2026-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.12.1a1...2.12.2a1)

**Merged pull requests:**

- fix: supported\_types is self-description, not a selection gate [\#449](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/449) ([JarbasAl](https://github.com/JarbasAl))

## [2.12.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.12.1a1) (2026-09-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.12.0a1...2.12.1a1)

**Merged pull requests:**

- fix: warn once when a configured transformer plugin is not installed [\#447](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/447) ([JarbasAl](https://github.com/JarbasAl))

## [2.12.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.12.0a1) (2026-09-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.6a2...2.12.0a1)

**Merged pull requests:**

- feat: TypedSlotsTransformer template \(OVOS-TRANSFORM-1 §3.7\) [\#445](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/445) ([JarbasAl](https://github.com/JarbasAl))

## [2.11.6a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.6a2) (2026-09-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.6a1...2.11.6a2)

**Merged pull requests:**

- Remove unused suppress\_activation field from IntentHandlerMatch [\#443](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/443) ([JarbasAl](https://github.com/JarbasAl))

## [2.11.6a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.6a1) (2026-09-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.5a1...2.11.6a1)

**Merged pull requests:**

- fix: allow ovos-config 3.x [\#437](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/437) ([JarbasAl](https://github.com/JarbasAl))

## [2.11.5a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.5a1) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.4a1...2.11.5a1)

**Merged pull requests:**

- fix: PHALPlugin.shutdown\(\) removes the handlers it actually registered [\#438](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/438) ([JarbasAl](https://github.com/JarbasAl))

## [2.11.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.4a1) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.3a1...2.11.4a1)

## [2.11.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.3a1) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.2a1...2.11.3a1)

## [2.11.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.2a1) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.1a4...2.11.2a1)

**Merged pull requests:**

- fix: dispatch ChatEngine.continue\_chat with keyword arguments [\#429](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/429) ([JarbasAl](https://github.com/JarbasAl))

## [2.11.1a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.1a4) (2026-08-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.1a3...2.11.1a4)

**Merged pull requests:**

- docs: add prerelease-quirks entry for 2.11.1a3 [\#432](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/432) ([JarbasAl](https://github.com/JarbasAl))
- fix: use the shared language-match helper for dialect configs [\#428](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/428) ([JarbasAl](https://github.com/JarbasAl))

## [2.11.1a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.1a3) (2026-08-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.1a2...2.11.1a3)

**Merged pull requests:**

- perf: remove transformer runner hot-path overhead [\#427](https://github.com/OpenVoiceOS/ovos-plugin-manager/pull/427) ([goldyfruit](https://github.com/goldyfruit))

## [2.11.1a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.1a2) (2026-07-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.1a1...2.11.1a2)

## [2.11.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.1a1) (2026-07-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.11.0a1...2.11.1a1)

## [2.11.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.11.0a1) (2026-07-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.10.2a1...2.11.0a1)

## [2.10.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.10.2a1) (2026-07-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.10.1a1...2.10.2a1)

## [2.10.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.10.1a1) (2026-07-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.10.0a1...2.10.1a1)

## [2.10.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.10.0a1) (2026-07-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.9.0a1...2.10.0a1)

## [2.9.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.9.0a1) (2026-07-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.8.0a1...2.9.0a1)

## [2.8.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.8.0a1) (2026-06-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.7.0a1...2.8.0a1)

## [2.7.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.7.0a1) (2026-06-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.6.1a2...2.7.0a1)

## [2.6.1a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.6.1a2) (2026-06-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.6.1a1...2.6.1a2)

## [2.6.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.6.1a1) (2026-06-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.6.0a1...2.6.1a1)

## [2.6.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.6.0a1) (2026-06-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.5.0a1...2.6.0a1)

## [2.5.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.5.0a1) (2026-06-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.4.1a1...2.5.0a1)

## [2.4.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.4.1a1) (2026-06-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.4.0a2...2.4.1a1)

## [2.4.0a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.4.0a2) (2026-05-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.4.0a1...2.4.0a2)

## [2.4.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.4.0a1) (2026-03-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.3.0a1...2.4.0a1)

## [2.3.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.3.0a1) (2026-03-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.3a1...2.3.0a1)

## [2.2.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.3a1) (2026-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.2a1...2.2.3a1)

## [2.2.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.2a1) (2026-01-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.1a5...2.2.2a1)

## [2.2.1a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.1a5) (2026-01-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.1a4...2.2.1a5)

## [2.2.1a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.1a4) (2026-01-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.1a3...2.2.1a4)

## [2.2.1a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.1a3) (2026-01-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.1a1...2.2.1a3)

## [2.2.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.1a1) (2026-01-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.0...2.2.1a1)

## [2.2.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.0) (2026-01-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.2.0a1...2.2.0)

## [2.2.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.2.0a1) (2026-01-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.1...2.2.0a1)

## [2.1.1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.1) (2026-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.1a6...2.1.1)

## [2.1.1a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.1a6) (2026-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.1a5...2.1.1a6)

## [2.1.1a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.1a5) (2026-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.1a4...2.1.1a5)

## [2.1.1a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.1a4) (2026-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.1a2...2.1.1a4)

## [2.1.1a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.1a2) (2025-12-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.1a1...2.1.1a2)

## [2.1.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.1a1) (2025-12-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.0...2.1.1a1)

## [2.1.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.0) (2025-11-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.1.0a1...2.1.0)

## [2.1.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.1.0a1) (2025-11-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.0.1a1...2.1.0a1)

## [2.0.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.0.1a1) (2025-10-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.0.0a2...2.0.1a1)

## [2.0.0a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.0.0a2) (2025-07-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/2.0.0a1...2.0.0a2)

## [2.0.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/2.0.0a1) (2025-07-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.4a2...2.0.0a1)

## [1.0.4a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.4a2) (2025-07-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.4a3...1.0.4a2)

## [1.0.4a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.4a3) (2025-07-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.4a1...1.0.4a3)

## [1.0.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.4a1) (2025-06-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.3...1.0.4a1)

## [1.0.3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.3) (2025-06-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.3a1...1.0.3)

## [1.0.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.3a1) (2025-06-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.2...1.0.3a1)

## [1.0.2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.2) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.2a1...1.0.2)

## [1.0.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.2a1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.1...1.0.2a1)

## [1.0.1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.1a1...1.0.1)

## [1.0.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.1a1) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.0...1.0.1a1)

## [1.0.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.0) (2025-06-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/1.0.0a1...1.0.0)

## [1.0.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/1.0.0a1) (2025-06-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.9.0...1.0.0a1)

## [0.9.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.9.0) (2025-05-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.9.0a2...0.9.0)

## [0.9.0a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.9.0a2) (2025-05-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.9.0a1...0.9.0a2)

## [0.9.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.9.0a1) (2025-05-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.7...0.9.0a1)

## [0.8.7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.7) (2025-05-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.7a1...0.8.7)

## [0.8.7a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.7a1) (2025-04-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.6...0.8.7a1)

## [0.8.6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.6) (2025-03-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.6a1...0.8.6)

## [0.8.6a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.6a1) (2025-03-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.5...0.8.6a1)

## [0.8.5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.5) (2025-03-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.5a1...0.8.5)

## [0.8.5a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.5a1) (2025-03-27)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.4...0.8.5a1)

## [0.8.4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.4) (2025-03-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.4a1...0.8.4)

## [0.8.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.4a1) (2025-03-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.3...0.8.4a1)

## [0.8.3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.3) (2025-01-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.3a1...0.8.3)

## [0.8.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.3a1) (2025-01-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.2...0.8.3a1)

## [0.8.2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.2) (2025-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.2a1...0.8.2)

## [0.8.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.2a1) (2025-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.1a1...0.8.2a1)

## [0.8.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.1a1) (2025-01-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.0...0.8.1a1)

## [0.8.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.0) (2025-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.8.0a1...0.8.0)

## [0.8.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.8.0a1) (2025-01-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.7.1...0.8.0a1)

## [0.7.1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.7.1) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.7.1a2...0.7.1)

## [0.7.1a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.7.1a2) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.7.1a1...0.7.1a2)

## [0.7.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.7.1a1) (2025-01-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.7.0...0.7.1a1)

## [0.7.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.7.0) (2024-11-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.7.0a1...0.7.0)

## [0.7.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.7.0a1) (2024-11-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.6.0...0.7.0a1)

## [0.6.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.6.0) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.6.0a1...0.6.0)

## [0.6.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.6.0a1) (2024-11-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.7a1...0.6.0a1)

## [0.5.7a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.7a1) (2024-11-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.6...0.5.7a1)

## [0.5.6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.6) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.6a1...0.5.6)

## [0.5.6a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.6a1) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.5...0.5.6a1)

## [0.5.5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.5) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.5a1...0.5.5)

## [0.5.5a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.5a1) (2024-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.4...0.5.5a1)

## [0.5.4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.4) (2024-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.4a1...0.5.4)

## [0.5.4a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.4a1) (2024-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.3...0.5.4a1)

## [0.5.3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.3) (2024-10-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.3a1...0.5.3)

## [0.5.3a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.3a1) (2024-10-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.2...0.5.3a1)

## [0.5.2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.2) (2024-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.2a1...0.5.2)

## [0.5.2a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.2a1) (2024-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.1...0.5.2a1)

## [0.5.1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.1) (2024-10-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.1a1...0.5.1)

## [0.5.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.1a1) (2024-10-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.0...0.5.1a1)

## [0.5.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.0) (2024-10-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.5.0a1...0.5.0)

## [0.5.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.5.0a1) (2024-10-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.4.0a1...0.5.0a1)

## [0.4.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.4.0a1) (2024-10-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.3.1...0.4.0a1)

## [0.3.1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.3.1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.3.1a1...0.3.1)

## [0.3.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.3.1a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.3.0...0.3.1a1)

## [0.3.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.3.0) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.3.0a1...0.3.0)

## [0.3.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.3.0a1) (2024-09-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.2.0...0.3.0a1)

## [0.2.0](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.2.0) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.2.0a1...0.2.0)

## [0.2.0a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.2.0a1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.1.1a1...0.2.0a1)

## [0.1.1a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.1.1a1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.1.1...0.1.1a1)

## [V0.1.1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.1.1) (2024-09-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V...V0.1.1)

## [V](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V) (2024-03-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a10...V)

## [V0.0.26a10](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a10) (2024-02-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a9...V0.0.26a10)

## [V0.0.26a9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a9) (2024-02-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a8...V0.0.26a9)

## [V0.0.26a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a8) (2024-02-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a7...V0.0.26a8)

## [V0.0.26a7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a7) (2024-02-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a6...V0.0.26a7)

## [V0.0.26a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a6) (2024-02-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a5...V0.0.26a6)

## [V0.0.26a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a5) (2024-01-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a4...V0.0.26a5)

## [V0.0.26a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a4) (2024-01-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a3...V0.0.26a4)

## [V0.0.26a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a3) (2023-12-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a2...V0.0.26a3)

## [V0.0.26a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a2) (2023-12-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.26a1...V0.0.26a2)

## [V0.0.26a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.26a1) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.25...V0.0.26a1)

## [V0.0.25](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.25) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.25a4...V0.0.25)

## [V0.0.25a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.25a4) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.25a3...V0.0.25a4)

## [V0.0.25a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.25a3) (2023-12-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.25a2...V0.0.25a3)

## [V0.0.25a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.25a2) (2023-12-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.25a1...V0.0.25a2)

## [V0.0.25a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.25a1) (2023-12-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24...V0.0.25a1)

## [V0.0.24](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24) (2023-10-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a18...V0.0.24)

## [V0.0.24a18](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a18) (2023-10-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a17...V0.0.24a18)

## [V0.0.24a17](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a17) (2023-10-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a16...V0.0.24a17)

## [V0.0.24a16](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a16) (2023-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a15...V0.0.24a16)

## [V0.0.24a15](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a15) (2023-10-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a14...V0.0.24a15)

## [V0.0.24a14](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a14) (2023-10-11)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a13...V0.0.24a14)

## [V0.0.24a13](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a13) (2023-10-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a12...V0.0.24a13)

## [V0.0.24a12](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a12) (2023-10-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a11...V0.0.24a12)

## [V0.0.24a11](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a11) (2023-10-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a10...V0.0.24a11)

## [V0.0.24a10](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a10) (2023-10-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a9...V0.0.24a10)

## [V0.0.24a9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a9) (2023-09-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a8...V0.0.24a9)

## [V0.0.24a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a8) (2023-09-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a6...V0.0.24a8)

## [V0.0.24a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a6) (2023-09-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a5...V0.0.24a6)

## [V0.0.24a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a5) (2023-07-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a4...V0.0.24a5)

## [V0.0.24a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a4) (2023-07-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a3...V0.0.24a4)

## [V0.0.24a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a3) (2023-07-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a2...V0.0.24a3)

## [V0.0.24a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a2) (2023-07-04)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.24a1...V0.0.24a2)

## [V0.0.24a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.24a1) (2023-06-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23...V0.0.24a1)

## [V0.0.23](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23) (2023-06-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a27...V0.0.23)

## [V0.0.23a27](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a27) (2023-06-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a26...V0.0.23a27)

## [V0.0.23a26](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a26) (2023-06-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a25...V0.0.23a26)

## [V0.0.23a25](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a25) (2023-06-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a24...V0.0.23a25)

## [V0.0.23a24](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a24) (2023-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a23...V0.0.23a24)

## [V0.0.23a23](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a23) (2023-05-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a22...V0.0.23a23)

## [V0.0.23a22](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a22) (2023-05-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a21...V0.0.23a22)

## [V0.0.23a21](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a21) (2023-05-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a20...V0.0.23a21)

## [V0.0.23a20](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a20) (2023-05-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a19...V0.0.23a20)

## [V0.0.23a19](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a19) (2023-05-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a18...V0.0.23a19)

## [V0.0.23a18](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a18) (2023-05-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a17...V0.0.23a18)

## [V0.0.23a17](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a17) (2023-05-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a16...V0.0.23a17)

## [V0.0.23a16](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a16) (2023-05-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a15...V0.0.23a16)

## [V0.0.23a15](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a15) (2023-05-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a14...V0.0.23a15)

## [V0.0.23a14](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a14) (2023-05-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a13...V0.0.23a14)

## [V0.0.23a13](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a13) (2023-05-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a12...V0.0.23a13)

## [V0.0.23a12](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a12) (2023-05-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a11...V0.0.23a12)

## [V0.0.23a11](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a11) (2023-05-06)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a10...V0.0.23a11)

## [V0.0.23a10](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a10) (2023-04-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a9...V0.0.23a10)

## [V0.0.23a9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a9) (2023-04-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a8...V0.0.23a9)

## [V0.0.23a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a8) (2023-04-13)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a7...V0.0.23a8)

## [V0.0.23a7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a7) (2023-04-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a6...V0.0.23a7)

## [V0.0.23a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a6) (2023-04-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a5...V0.0.23a6)

## [V0.0.23a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a5) (2023-04-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a4...V0.0.23a5)

## [V0.0.23a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a4) (2023-03-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a3...V0.0.23a4)

## [V0.0.23a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a3) (2023-03-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a2...V0.0.23a3)

## [V0.0.23a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a2) (2023-03-31)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.23a1...V0.0.23a2)

## [V0.0.23a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.23a1) (2023-03-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22...V0.0.23a1)

## [V0.0.22](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22) (2023-03-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a9...V0.0.22)

## [V0.0.22a9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a9) (2023-03-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a8...V0.0.22a9)

## [V0.0.22a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a8) (2023-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a7...V0.0.22a8)

## [V0.0.22a7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a7) (2023-02-23)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a6...V0.0.22a7)

## [V0.0.22a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a6) (2023-02-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a5...V0.0.22a6)

## [V0.0.22a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a5) (2023-02-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a4...V0.0.22a5)

## [V0.0.22a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a4) (2023-02-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a3...V0.0.22a4)

## [V0.0.22a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a3) (2023-02-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a2...V0.0.22a3)

## [V0.0.22a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a2) (2023-02-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.22a1...V0.0.22a2)

## [V0.0.22a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.22a1) (2023-01-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21...V0.0.22a1)

## [V0.0.21](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21) (2023-01-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a8...V0.0.21)

## [V0.0.21a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a8) (2023-01-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a7...V0.0.21a8)

## [V0.0.21a7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a7) (2023-01-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a6...V0.0.21a7)

## [V0.0.21a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a6) (2022-12-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a5...V0.0.21a6)

## [V0.0.21a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a5) (2022-12-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a4...V0.0.21a5)

## [V0.0.21a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a4) (2022-12-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a3...V0.0.21a4)

## [V0.0.21a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a3) (2022-11-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a2...V0.0.21a3)

## [V0.0.21a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a2) (2022-11-19)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.21a1...V0.0.21a2)

## [V0.0.21a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.21a1) (2022-11-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20...V0.0.21a1)

## [V0.0.20](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20) (2022-11-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20a6...V0.0.20)

## [V0.0.20a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20a6) (2022-11-10)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20a5...V0.0.20a6)

## [V0.0.20a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20a5) (2022-11-09)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20a4...V0.0.20a5)

## [V0.0.20a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20a4) (2022-11-08)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20a3...V0.0.20a4)

## [V0.0.20a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20a3) (2022-11-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20a2...V0.0.20a3)

## [V0.0.20a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20a2) (2022-11-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.20a1...V0.0.20a2)

## [V0.0.20a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.20a1) (2022-10-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19...V0.0.20a1)

## [V0.0.19](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19) (2022-10-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a12...V0.0.19)

## [V0.0.19a12](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a12) (2022-10-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a11...V0.0.19a12)

## [V0.0.19a11](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a11) (2022-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a10...V0.0.19a11)

## [V0.0.19a10](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a10) (2022-10-21)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a9...V0.0.19a10)

## [V0.0.19a9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a9) (2022-10-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a8...V0.0.19a9)

## [V0.0.19a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a8) (2022-10-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a7...V0.0.19a8)

## [V0.0.19a7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a7) (2022-10-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a6...V0.0.19a7)

## [V0.0.19a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a6) (2022-10-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a5...V0.0.19a6)

## [V0.0.19a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a5) (2022-10-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a4...V0.0.19a5)

## [V0.0.19a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a4) (2022-09-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a3...V0.0.19a4)

## [V0.0.19a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a3) (2022-09-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a2...V0.0.19a3)

## [V0.0.19a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a2) (2022-09-16)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.19a1...V0.0.19a2)

## [V0.0.19a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.19a1) (2022-08-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18...V0.0.19a1)

## [V0.0.18](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18) (2022-08-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a13...V0.0.18)

## [V0.0.18a13](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a13) (2022-08-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a12...V0.0.18a13)

## [V0.0.18a12](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a12) (2022-08-02)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a11...V0.0.18a12)

## [V0.0.18a11](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a11) (2022-07-29)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a10...V0.0.18a11)

## [V0.0.18a10](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a10) (2022-07-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a9...V0.0.18a10)

## [V0.0.18a9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a9) (2022-07-07)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a8...V0.0.18a9)

## [V0.0.18a8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a8) (2022-06-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a7...V0.0.18a8)

## [V0.0.18a7](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a7) (2022-06-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a6...V0.0.18a7)

## [V0.0.18a6](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a6) (2022-06-15)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a5...V0.0.18a6)

## [V0.0.18a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a5) (2022-06-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a4...V0.0.18a5)

## [V0.0.18a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a4) (2022-06-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a3...V0.0.18a4)

## [V0.0.18a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a3) (2022-05-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a2...V0.0.18a3)

## [V0.0.18a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a2) (2022-05-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.18a1...V0.0.18a2)

## [V0.0.18a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.18a1) (2022-05-22)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.17...V0.0.18a1)

## [V0.0.17](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.17) (2022-04-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.17a2...V0.0.17)

## [V0.0.17a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.17a2) (2022-04-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.17a1...V0.0.17a2)

## [V0.0.17a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.17a1) (2022-04-20)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.16...V0.0.17a1)

## [V0.0.16](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.16) (2022-03-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.16a3...V0.0.16)

## [V0.0.16a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.16a3) (2022-03-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.16a2...V0.0.16a3)

## [V0.0.16a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.16a2) (2022-03-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.16a1...V0.0.16a2)

## [V0.0.16a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.16a1) (2022-03-30)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.15...V0.0.16a1)

## [V0.0.15](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.15) (2022-03-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.15a2...V0.0.15)

## [V0.0.15a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.15a2) (2022-03-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.15a1...V0.0.15a2)

## [V0.0.15a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.15a1) (2022-03-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.14...V0.0.15a1)

## [V0.0.14](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.14) (2022-03-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.14a5...V0.0.14)

## [V0.0.14a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.14a5) (2022-03-26)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.14a4...V0.0.14a5)

## [V0.0.14a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.14a4) (2022-03-18)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.14a3...V0.0.14a4)

## [V0.0.14a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.14a3) (2022-03-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.14a2...V0.0.14a3)

## [V0.0.14a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.14a2) (2022-03-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.14a1...V0.0.14a2)

## [V0.0.14a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.14a1) (2022-03-14)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.13...V0.0.14a1)

## [V0.0.13](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.13) (2022-03-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.13a1...V0.0.13)

## [V0.0.13a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.13a1) (2022-03-12)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.12...V0.0.13a1)

## [V0.0.12](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.12) (2022-03-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.12a1...V0.0.12)

## [V0.0.12a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.12a1) (2022-03-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.11...V0.0.12a1)

## [V0.0.11](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.11) (2022-03-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.11a5...V0.0.11)

## [V0.0.11a5](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.11a5) (2022-03-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.11a4...V0.0.11a5)

## [V0.0.11a4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.11a4) (2022-03-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.11a3...V0.0.11a4)

## [V0.0.11a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.11a3) (2022-03-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.11a2...V0.0.11a3)

## [V0.0.11a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.11a2) (2022-03-03)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.11a1...V0.0.11a2)

## [V0.0.11a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.11a1) (2022-03-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.10...V0.0.11a1)

## [V0.0.10](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.10) (2022-03-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.10a1...V0.0.10)

## [V0.0.10a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.10a1) (2022-03-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.9...V0.0.10a1)

## [V0.0.9](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.9) (2022-03-01)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.8a3...V0.0.9)

## [V0.0.8a3](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.8a3) (2022-02-28)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.8a2...V0.0.8a3)

## [V0.0.8a2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.8a2) (2022-02-25)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.8a1...V0.0.8a2)

## [V0.0.8a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.8a1) (2022-02-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.8...V0.0.8a1)

## [V0.0.8](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.8) (2022-02-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/V0.0.7a1...V0.0.8)

## [V0.0.7a1](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/V0.0.7a1) (2022-02-24)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.0.4...V0.0.7a1)

## [0.0.4](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.0.4) (2022-02-17)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/0.0.2...0.0.4)

## [0.0.2](https://github.com/OpenVoiceOS/ovos-plugin-manager/tree/0.0.2) (2021-11-05)

[Full Changelog](https://github.com/OpenVoiceOS/ovos-plugin-manager/compare/c73ba5973781e871f9434113b84bd5d2845ae1d6...0.0.2)



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*

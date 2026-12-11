Functions:
R - 0x01 
W - 0x02 
RW - 0x03
INC - 0x04 
DEC - 0x05

## Implementation reference

The table below is intentionally ordered by protocol parameter number so PR
reviewers can compare `ecoventv2.py` with the source PDFs without translating
Home Assistant entity names back into protocol rows. The full side-by-side PDF
table remains below this section.

Source PDFs:

- [Connection to a "Smart Home" system - connection guide (B133-4-1EN-02)](https://blaubergventilatoren.net/download/vento-inhome-manual-14758.pdf)
- [Smart Wi-Fi connection guide B168-1EN-01](https://blaubergventilatoren.net/download/smart-wi-fi-manual-8533.pdf)
- [Vento Expert A50-1 S10 W V.2 manual 7521](https://blaubergventilatoren.net/download/vento-expert-a50-1-s10-w-v2-manual-7521.pdf)
- [Vento Expert DUO A30-1 S10 W V.2 manual 14758](https://blaubergventilatoren.net/download/vento-expert-duo-a30-1-s10-w-v2-manual-14758.pdf)
- [TwinFresh Style Wi-Fi manual 19765](https://ventilation-system.com/download/twinfresh-style-wi-fi-manual-19765.pdf)
- [TwinFresh Style Wi-Fi mini manual 19765](https://ventilation-system.com/download/twinfresh-style-wi-fi-mini-manual-19765.pdf)
- [Breezy Eco manual 21433](https://ventilation-system.com/download/breezy-eco-manual-21433.pdf)
- [Freshpoint manual 16999](https://blaubergventilatoren.net/download/freshpoint-manual-16999.pdf)
- [Freshpoint 160/200-E (Pro) datasheet 9055](https://blaubergventilatoren.net/download/freshpoint-datasheet-9055.pdf)
- [Freshpoint 160/200-E (Pro) user manual 9552](https://blaubergventilatoren.net/download/freshpoint-manual-9552.pdf)
- [Freshbox 100 WiFi connection guide B73-9-1EN-01](https://blaubergventilatoren.net/download/freshbox-100-wifi-datasheet-7508.pdf)
- [Micra 100 WiFi Smart Home connection guide V73-9-1EN-01](https://ventilation-system.com/download/micra-100-wifi-manual-19886.pdf)
- [Arc Smart Smart House CO2 connection guide](https://ventilation-system.com/download/arc-smart-manual-21863.pdf)
- [O2 Supreme Smart Home connection guide B255-1EN-01](https://blaubergventilatoren.net/download/o2-supreme-manual-15274.pdf)

### Spec and observed firmware differences

The manufacturer PDFs are treated as parameter-map evidence, not as a guarantee
that every firmware answers every documented row in every poll. Current issue
reports and earlier compatibility fixes show these differences:

### Observed device behavior

| Source | Unit type | Marketing model / family | Firmware | Observed behavior |
| -- | -- | -- | -- | -- |
| Issue #76 | `0x0300` | Blauberg VENTO Expert / VENTS TwinFresh Expert; reporter also noted original Vento 50 | `0.4 2019-12-20` on maintainer devices | Full polls can return valid rows including `0x0044` while `0x0001`/`0x0002` remain absent after retry; optional omissions must not make the fan unavailable. |
| Issue #85 | `0x0300` | Blauberg VENTO Expert / VENTS TwinFresh Expert | reporter firmware not supplied | Quick polls can return valid tracked rows while `0x0044` is absent even after an individual retry; a single manual-speed row is not universally stable. |
| Issue #78 | `0x0300` | Blauberg Vento Expert A50-1 W V.2, no extra sensor modules | `0.4 2019-12-20` | Explicitly rejects optional preset-speed rows `0x003A`..`0x003F` and filter-timer setpoint `0x0063`. |
| Issue #78 comment | `0x0300` | Blauberg VENTO Expert A50-1 S10 W V.2 | `0.8 2023-11-04`, `0.9 2024-07-08` | Reporter did not see the same hardware/profile mismatch, so the rows may still exist on newer A50 firmware. |
| Issue #82 | `0x0300` | Blauberg VENTO Expert A50-1 S8 W V.3 with humidity sensor | `0.7 2021-10-04` | Explicitly rejects the same optional preset-speed rows `0x003A`..`0x003F` and filter-timer setpoint `0x0063`; this is the same known Vento option-row variant as Issue #78. |
| Issue #84 | `0x0300` | Blauberg VENTO Expert A50-1 S10 Pro / W V.2 | `0.7 2021-10-04`; another unit `0.9 2024-07-08` | Firmware `0.7` rejects preset-speed rows `0x003A`..`0x003F` and filter timer `0x0063`; firmware `0.9` rejects only the preset-speed rows and accepts `0x0063`. |
| Issue #94 | `0x0300` | Blauberg VENTO Expert 50 m3/h Wi-Fi, only Wi-Fi option installed | `0.6 2021-05-17` | Explicitly rejects only filter-timer setpoint `0x0063`; this row is optional for the reported old firmware and must not reopen the same hardware/profile Repair. |
| Issue #97 | `0x0300` | Blauberg VENTO Expert / VENTS TwinFresh Expert | `0.6 2021-05-17` | Explicitly rejects optional preset-speed rows `0x003A`..`0x003F`; these family-level option rows remain known when the same firmware-specific policy also adds the Issue #94 filter-timer exception. |
| Issue #110 | `0x1A00` | VENTO inHome old / TwinFresh Atmo old | `1.0 2023-12-03` | Explicitly rejects preset-speed rows `0x003A`..`0x003F` and filter-timer setpoint `0x0063`; unrelated unsupported rows remain reportable. |
| Issue #118 | `0x0300` | Blauberg VENTO Expert / VENTS TwinFresh Expert | firmware not yet reported | Explicitly rejects only filter-timer setpoint `0x0063` while firmware is reported unknown/unreported; this is the known optional-row variant and must not reopen the hardware/profile Repair. |
| Issue #80 | `0x0400` | Blauberg VENTO Expert DUO A30-1 S10 W V.2 | `0.7 2021-10-04` | Explicitly rejects the same optional preset-speed rows `0x003A`..`0x003F` and filter-timer setpoint `0x0063`. |
| Issue #90 | `0x0500` | Blauberg VENTO Expert A30 / VENTS TwinFresh Expert RW-30; reporter linked Blauberg Mini Air Smart Wi-Fi | `0.3 2020-08-26` | Explicitly rejects optional analog-voltage rows `0x0016`, `0x002D`, `0x00B8`, and `0x0305`, preset-speed rows `0x003A`..`0x003F`, fan2 speed `0x004B`, and filter timer `0x0063`. |
| Issue #95 | `0x0500` | Blauberg VENTO Expert A30 / VENTS TwinFresh Expert RW-30 | `0.5 2021-10-04` | Explicitly rejects the same optional analog-voltage, preset-speed, fan2-speed, and filter-timer rows as the older Issue #90 firmware. |
| Issue #134 | `0x0500` | Blauberg VENTO Expert A30 / VENTS TwinFresh Expert RW-30 | `0.4 2021-05-17` | Explicitly rejects the same optional analog-voltage, preset-speed, fan2-speed, and filter-timer rows as the Issue #90 and #95 firmware. |
| [Issue #139](https://github.com/gody01/ecovent_v2/issues/139) | `0x1100` | VENTS Breezy Eco 160, Wi-Fi only, no sensor modules; reports Breezy 160 / Freshpoint 160 | `0.7 2023-10-02` | Explicitly rejects ten sensor/screen rows: `0x0011`, `0x001A`, `0x0025`, `0x0027`, `0x0315`, `0x031F`, `0x0320`, `0x0403`, `0x0404`, `0x0405`. Unlike the known 0.8/0.12 variants, `0x0129` recovery efficiency works and reads 76%. |
| [Issue #141](https://github.com/gody01/ecovent_v2/issues/141) | `0x0100` | ECONOPRIME DF270 Connect / Econology DF270 Connect | `0.42 2023-11-08` | `0x0070` (`rtc_date`) reports `16010b1a` (`2026-11-22`, Sunday) with weekday `1` instead of ISO `7`. |
| [Issue #142](https://github.com/gody01/ecovent_v2/issues/142) | `0x0300` | Blauberg VENTO Expert / VENTS TwinFresh Expert | `0.9 2024-07-08` | `0x0070` (`rtc_date`) reports `01010100` (`2000-01-01`, Saturday) with weekday `1`, the uninitialized power-on RTC default. |
| Issue #86 | `0x0300` | Flexit Roomie One WiFi V2, reported as `Romventilator Roomie One WiFi V2` | `0.7 2021-10-04` | Reporter confirms the Flexit/Romventilator marketing variant on the shared Vento profile; it rejects the known optional rows `0x003A`..`0x003F` and `0x0063`. |
| Issue #92 | `0x0600` | Blauberg Smart Wi-Fi / VENTS iFan Wi-Fi | `2.2 2022-06-16` | Three extract-fan devices explicitly reject motion rows `0x000B` and `0x0012` but remain controllable from Home Assistant when state `0x0001` and fan speed `0x0004` are used as the automatic-poll liveness rows. |
| This PR | `0x0D00` | Flexit Bodo Supreme, a Flexit-branded bathroom extract fan sold on the Norwegian market | `0.2 2024-06-24` | Self-reports unit type `0x0D00` and runs the `arc` profile with no rejected rows, so the profile match comes from the device rather than from the marketing name. |

| Area | PDF / implementation expectation | Observed device behavior | Integration policy |
| -- | -- | -- | -- |
| Vento/TwinFresh availability rows | The Vento-family map documents `0x0001` (`state`), `0x0002` (`speed`), and, in the B133 Vento guide, `0x0044` (`man_speed`). | Issue #76 shows `0x0001`/`0x0002` can be absent; Issue #85 shows `0x0044` can also be absent while other requested rows are tracked. | Do not treat one row as universally stable. A Vento full/quick poll is available when the device returns at least one tracked requested row; soft-missing control rows retain their last known values and are retried on the next poll (gody01/ecovent_v2#100). Explicitly unsupported rows are still cleared and suppressed. An empty or untracked response still fails the poll. |
| Vento Expert A30 / A50-1 / DUO A30 option rows | The Vento-family maps include analog-voltage, preset-speed, secondary-fan, and filter-timer rows such as `0x0016`, `0x002D`, `0x003A` through `0x003F`, `0x004B`, `0x0063`, `0x00B8`, and `0x0305`. | The observation table above shows old A30, A50, and DUO A30 firmware can reject some or all of those rows, but newer A50 firmware may still support the filter timer. | Keep the rows in the Vento entity map because other Vento-family devices and newer firmware may support them, but treat their `0xFD` replies as unsupported optional data for known firmware-specific `0x0300`/`0x0400`/`0x0500` variants. Do not use those optional rows as proof that the device itself is unavailable or as a repeated hardware/profile report by themselves. Known-variant exclusions are keyed by the exact `(profile, unit type, firmware)` tuple, and a `None` firmware key is itself an exact tuple: on `0x0300` with firmware unreported, only the rejected filter-timer setpoint `0x0063` is known (Issue #118), while additional rejected rows outside existing family/firmware exemptions and reported-but-unmapped firmware strings stay reportable. Generated unsupported-entity handling and device controls are unchanged, and a device that supports `0x0063` keeps the entity. |
| VENTO inHome old / TwinFresh Atmo old option rows | The shared Vento map includes the six preset-speed rows and filter-timer setpoint. | Issue #110 identifies `0x1A00`, firmware `1.0 2023-12-03`, explicitly rejecting those seven optional rows. | Keep the shared map for variants that support them; treat only this exact firmware tuple's seven rejections as known. Other rejected rows remain reportable. |
| TwinFresh manual-speed row | The B133 Vento guide explicitly lists parameter `0x0044`; the TwinFresh Style PDFs reference manual speed mode `255` using parameter 68 but omit a separate `0x0044` table row. | TwinFresh-family devices and the Home Assistant silent manual-speed path use the manual-speed row successfully. | Keep `0x0044` in the shared `vento` profile because both document the manual-speed mode path, even though one PDF omits the row from its table. |
| Breezy/Freshpoint standard sensor rows | Freshpoint product documents describe relative humidity and four built-in temperature sensors on standard and Pro units; only the Pro package adds tVOC/CO2eq air-quality sensing. | Issue #74 reports a Freshpoint 160 whose humidity, built-in temperature, CO2, VOC, recovery-efficiency, and schedule entities stay unknown while the fan still works. Earlier reports also showed optional rows omitted or explicitly rejected. | Keep `0x0001`, `0x0002`, and `0x0044` as Breezy/Freshpoint availability rows. Missing non-critical rows are retried/backed off without affecting coordinator availability; known-value retention for intermittent CO2/RPM misses is specified below. Explicitly unsupported feature rows remain unavailable. |
| Freshpoint/Breezy soft-missing measurements | RPM rows `0x004A`/`0x004B` and CO2 row `0x0027` are optional measurements in automatic polling. | Issue #104 reports intermittent CO2 gaps and #111 reports fan2 becoming unknown after Party/Turbo; no raw device capture was supplied. Fixture-driven polls confirm that a valid partial reply can omit these rows. | Soft misses previously cleared known values. Keep a previously decoded measurement for three consecutive requested-read misses, clearing it on the fourth; backoff polls count too. Successful reads reset the count. Explicit `0xFD` unsupported or malformed rows still clear immediately. Cold-start missing rows remain unknown. This policy does not change RPM or writable-threshold bounds. |
| Freshpoint CO2 measurement | The [Freshpoint connection guide](https://blaubergventilatoren.net/download/freshpoint-manual-16999.pdf) lists `0x0027` as a two-byte measurement with a 0-2000 ppm range. | [gody01/ecovent_v2#104](https://github.com/gody01/ecovent_v2/issues/104) shows vendor-app readings of 2014 ppm (current) and 2272 ppm (maximum), while HA shows unknown. Its chart also shows unknown current state with plotted values mostly below 2000 ppm; no packet capture was supplied. | Accept the unsigned two-byte measurement without the contradicted range cap. Keep malformed-width rejection and the independent 400-2000 ppm writable `0x001A` threshold bound. The report does not establish a physical maximum or sentinel values; the chart is consistent with intermittent omissions as well as the reported high readings. |
| Freshpoint fan RPM measurement | The [Freshpoint connection guide](https://blaubergventilatoren.net/download/freshpoint-manual-16999.pdf) lists `0x004A`/`0x004B` as unsigned two-byte values with a 0…5000 rpm range. | [gody01/ecovent_v2#113](https://github.com/gody01/ecovent_v2/issues/113) reports both RPM sensors becoming unknown in Party/Turbo; no RPM above 5000 was supplied. | Accept the unsigned two-byte measurement without the PDF table cap; retain exact-width rejection. This follows the CO2 precedent in [#104](https://github.com/gody01/ecovent_v2/issues/104), where readings exceeded its listed range. |
| Freshpoint standard optional hardware | Profiles include optional CO2/VOC/display rows. | [gody01/ecovent_v2#107](https://github.com/gody01/ecovent_v2/issues/107): `0x1100`, firmware `0.8 2024-03-15`, rejects the same 11 optional rows as the known `0.12 2025-09-01` variant. | Keep explicitly rejected rows unavailable, but suppress the Repair for this exact known tuple. Reported-but-unmapped firmware strings and additional rejected rows remain reportable; an unreported (`None`) firmware is only known through its own exact tuple entry, as in Issue #118. |
| Breezy Eco 160 firmware 0.7 optional hardware | The shared Breezy map includes optional sensor/screen rows and recovery efficiency `0x0129`. | [gody01/ecovent_v2#139](https://github.com/gody01/ecovent_v2/issues/139) reports `0x1100`, firmware `0.7 2023-10-02`, rejecting the ten sensor/screen rows listed above while `0x0129` reads 76%. | Suppress the Repair only for those ten explicit rejections on this exact tuple. Keep recovery efficiency available when answered; an unexpected rejection of `0x0129` or any other row still requests a report. Keep the shared profile and existing unit-type names; the marketing name alone does not establish a `0x1400` identity. |
| Smart Wi-Fi / iFan motion rows | The Smart Wi-Fi PDF documents motion status `0x000B` and motion sensor permission `0x0012` in the extract-fan map. | Issue #92 shows firmware `2.2 2022-06-16` can explicitly reject those motion rows on Smart Wi-Fi/iFan devices without affecting fan state, RPM/speed data, or HA control. | Keep the rows in the extract-fan entity map because other Smart Wi-Fi/iFan hardware may support motion features, but use only `0x0001` state and `0x0004` fan speed as extract-fan automatic-poll availability rows. Treat `0x000B`/`0x0012` as a known unsupported optional pair for the reported firmware so it does not repeatedly request another hardware/profile mismatch report by itself. |
| Explicit `0xFD` unsupported markers | Source tables list readable rows, but the protocol can still answer an individual row with an unsupported marker. | Some firmware acknowledges a request with `0xFD` instead of returning fresh data. | Treat `0xFD` as "controller answered, but this row has no fresh value." Required rows still fail; optional rows become unavailable and may be removed from later automatic polls. |
| Learned protocol capabilities | Unsupported optional rows, retry backoff, and bulk-read support are observations about one reported unit type and firmware. | A controller firmware update or changed unit identity can invalidate those observations without recreating the Home Assistant config entry, while one transient bulk timeout does not prove bulk reads are permanently unsupported. | Clear learned capability state when firmware or unit type changes, while preserving it when the same identity is merely read again. Re-probe bulk reads after ten successful individual-read cycles. Apply entity visibility changes only after a successful refresh, and reload the config entry after a confirmed identity change so metadata, coordinator caches, and profile-specific entities are rebuilt together. |
| Weekly schedule rows | Vento/TwinFresh and Breezy/Freshpoint tables document `0x0072` (`weekly_schedule_state`) and `0x0077` (`weekly_schedule_setup`). | Some variants do not answer schedule rows during setup/reload, and probing all schedule records can cause delays. The `0x0077` table describes a final 24:00 period, while [gody01/ecovent_v2#102](https://github.com/gody01/ecovent_v2/issues/102#issuecomment-5624612590) supplied valid final `23:59` frames for both reported TwinFresh firmware identities; only posted payload templates are available, not a full 8x28 capture. | Load the full schedule cache only after `0x0072` reports a known `on`/`off` state. If `0x0072` is unavailable, keep the fan available and leave schedule entities unavailable. For BGCP, retain and write an exact final `00:00` or `23:59` and its reserved byte; reject other terminal ends before any write. This rule does not apply to A21 Modbus scheduling. |
| Packet completeness | The guides impose a 256-byte packet limit, while older integration versions could accept a valid but partial response as a complete refresh. | Firmware can return a valid response that omits requested rows without using `0xFD`. | Split full polls into protocol-safe chunks, verify returned parameter ids, retry omitted rows individually, and distinguish required rows from optional rows. |
| Response validation | Protocol type is `0x02`, controller IDs are 16 bytes, passwords are at most 8 bytes, and a controller reply uses response function `0x06`. For write-with-response function `0x03`, the reply reports the status of the requested parameters. Marker `0xFF` changes the active parameter-id high-byte page until another page marker changes it. | A checksum-valid packet from another controller, with another envelope value, nested/reserved markers, duplicate/conflicting status for one row, a malformed payload tail, an empty/different-row reply, an `0xFD` rejection, or a different echoed value is not proof that the requested command succeeded. A stale packet received after the current UDP send failed is not a reply to that command. Omitting `0xFF 0x00` after a high-page row also turns following low-page rows into different parameters. Applying a valid prefix before rejecting the tail would corrupt cached state. | Outside explicit discovery, require the response controller ID to match the configured controller. Do not call receive after a failed send. Validate the complete envelope and payload first, then apply decoded values atomically. Report a read successful only when it contains a requested row or explicit requested-row status; callers that need a fresh value reject `0xFD`. Report a write successful only when every requested row, including opportunistically batched rows, is echoed with the requested raw value and none is rejected, and reject main or opportunistic semantic batches before transport if any requested key is unmapped. Emit an explicit page change whenever a batch crosses parameter pages, including a return to page `0x00`. |
| Alarm list validation | Breezy/Freshbox alarm lists contain two-byte records. | An unpaired trailing byte cannot describe a complete alarm. | Reject the malformed list rather than silently dropping the trailing byte. |
| Shared parameter numbers across families | Several manuals reuse the same parameter ids for different device families. | `0x0002`, `0x0014`, `0x0068`, `0x0401`, and other rows do not always have the same semantics between Vento, extract-fan, Breezy/Freshpoint, Freshbox, and Arc profiles. | Keep profile-specific parameter maps instead of treating one PDF as a universal superset. |
| A21 / Modbus controllers | VENTS A21 documents Modbus TCP/RTU and a controller identity at input register `37`. | A21 does not publish a BGCP `0x00B9` unit type and does not use the UDP BGCP parameter map. | Implement A21 as a separate Modbus transport. Do not infer BGCP compatibility from physical/OEM similarity alone. |
| Unit-type parsing | The PDFs list unit-type values read from BGCP parameter `0x00B9`. | This parser stores those two response bytes as parser keys such as `0x0300`, and no reviewed PDF documents device type `7` / parser key `0x0700`. | Keep the byte-swapped parser keys documented next to the PDF values. Rows such as `0x0007` are parameters, not unit-type values. |
| Vento-family `0x0306` | The Vento/TwinFresh schedule table uses schedule speed values. | A response such as `0x0306=03` can be confused with an unrelated beeper/status row if the wrong family table is applied. | Treat `0x0306` as `schedule_speed` for the Vento-family profile; Breezy/Freshpoint has its own beeper row at `0x0401`. |
| BGCP RTC calendar weekday (`0x0070`) | The BGCP guides document `0x0070` byte 2 as `RTC day of the week (1…7)` without specifying Monday=1 vs Sunday=1. | [gody01/ecovent_v2#141](https://github.com/gody01/ecovent_v2/issues/141) reports `2026-11-22` (Sunday) with weekday `1`, and [gody01/ecovent_v2#142](https://github.com/gody01/ecovent_v2/issues/142) reports the uninitialized `2000-01-01` RTC default with weekday `1`. | Accept any `1..7` weekday on `0x0070` read while keeping exact 4-byte width, `0..99` year, and Gregorian calendar-date validation; keep ISO `isoweekday()` on outbound `set_rtc_datetime`. Clock comparison ignores `_rtc_weekday`, matching the A21 Modbus policy (#122). |

These differences do not currently prove that the PDFs are being read upside
down. They show that the PDFs describe the broad protocol surface, while real
controllers and firmware variants may omit, reject, or defer documented rows.
The integration should therefore use documented maps for entity discovery and
profile selection, but use observed stable control rows for coordinator
availability.

For practical maintainer steps when fixing these reports, see
[`docs/protocol-fix-howto.md`](docs/protocol-fix-howto.md).

Cross-brand and candidate OEM research sources:

- [ECONOPRIME DF 270 Connect product page](https://www.econology.fr/df-270-connect-econoprime-vmc-double-flux.html)
- [ECONOPRIME DF 270 / DF 270 Connect manual](https://www.econology.fr/media/attachment/file_pdf/notice_utilisation_df_270_econoprime_v5.pdf)
- [ECONOPRIME DF Connect / Blauberg Home application manual](https://www.econology.fr/media/attachment/file/n/o/notice_installateur-application_df_connect5_v3_5.pdf)
- [ECONOPRIME A22 WiFi panel page](https://www.econology.fr/panneau-de-commande-a22-wifi-vmc-double-flux-df-connect-econoprime.html)
- [ECONOPRIME Bora family page](https://www.econology.fr/bora-extracteur-d-air-double-flux-econoprime.html)
- [ECONOPRIME Bora 160/200 manual](https://www.econology.fr/media/attachment/file_pdf/notice_utilisateur_bora.pdf)

- [VENTS VUT 270 V5B EC A21 product page](https://ventilation-system.com/product/vut-270-v5b-ec-a21)
- [VENTS VUT/VUE V5B EC datasheet 19690](https://ventilation-system.com/download/vut-v5b-ec-datasheet-19690.pdf)
- [VENTS VUT/VUE V5(B) EC user manual V170-1EN-09](https://ventilation-system.com/download/vut-v5b-ec-manual-19693.pdf)
- [A21 Modbus table V55-8-1EN-02](https://ventilation-system.com/download/vut-v5b-ec-manual-19669.pdf)
- [A21 wireless control system manual V55-8EN-05](https://ventilation-system.com/download/vut-v5b-ec-manual-19670.pdf)

### Model lineage names

The confirmed Blauberg and VENTS manuals describe one platform across sibling
brands, official family names, external relabels, and candidate OEM names.
VENTS is treated as an official sibling brand, not as a Blauberg relabel.
ECONOPRIME is tracked separately because its unit type and working VENTO profile
are community-tested, while its physical OEM remains unconfirmed.

The code keeps these layers separate:

- `manufacturer_group`: upstream platform/factory layer.
- `brand`: Blauberg Ventilatoren, VENTS, SIKU, Flexit, DUKA, OXXIFY, and other
  marketing brands.
- `family`: VENTO Expert, TwinFresh Expert, Freshbox, Micra, Breezy,
  Freshpoint, and similar product families.
- `model`: exact sellable marketing spelling.
- `device_type`: native BGCP value from parameter `0x00B9`.
- `parser_key`: byte-swapped integer used by this parser.
- `evidence`: `official_group`, `official_listing`, `protocol_pdf`,
  `community_tested`, `observed`, `app_by_blauberg`, `documentary_match`,
  `catalog_label`, or `candidate`. A `documentary_match` remains a candidate until its BGCP unit
  type is captured or documented.

Only concise primary names and explicit compatibility aliases are used for the
parser-facing Home Assistant unit-type string. The structured `official_names`,
`relabels`, and `candidates` metadata is for reviewability and issue matching;
candidates are not shown as confirmed model names until a device reports
`0x00B9`.

| Unit type | Primary name | Official same-group names | External relabel/candidate notes |
| -- | -- | -- | -- |
| `0x0100` | ECONOPRIME DF270 Connect | ECONOPRIME DF270; ECONOPRIME DF270 Connect | A reported unit identifies as `256` and works with the `vento` profile. Detailed first-party product/manual/A22 evidence makes VENTS VUT 270 V5B EC A21 a `documentary_match`, but A21 publishes Modbus rather than a BGCP `0x00B9` bridge. |
| `0x0200` | Blauberg Freshbox 100 WiFi / VENTS Micra 100 WiFi | Freshbox 100 WiFi/ERV/E/E2 variants; Vents Micra 100 WiFi/ERV/E/E2 variants | Dedicated `freshbox` AHU profile |
| `0x0300` | Blauberg VENTO Expert / VENTS TwinFresh Expert | VENTO Expert A50/A85/A100 V.2; VENTO Expert A50 V.3; TwinFresh Expert RW1-50/85/100 V.2; TwinFresh Expert RW1-50 V.3 | SIKU RV 50, DUKA One S6W, RL 50RVW, Winzel RW1-50, and reporter-confirmed Flexit Roomie One WiFi V2 / Romventilator Roomie One WiFi V2 are tracked relabels; Flexit Roomie Dual, Aura One WiFi, Muto, DUKA One Pro 50, and NIBE DVC 10-50W remain candidates |
| `0x0400` | Blauberg VENTO Expert Duo / VENTS TwinFresh Expert Duo | VENTO Expert DUO A30 V.2; TwinFresh Expert Duo RW1-30 V.2 | SIKU RV 30 DW, Flexit Roomie Dual, DUKA One S6BW, and RL 30DVW are tracked as relabel/candidate evidence |
| `0x0500` | Blauberg VENTO Expert A30 / VENTS TwinFresh Expert RW-30 | VENTO Expert A30 V.2; TwinFresh Expert RW-30 V.2 | SIKU RV 25 and RL 25RVW remain candidates until live `0x00B9` evidence |
| `0x0600` | Blauberg Smart Wi-Fi / VENTS iFan Wi-Fi | Smart Wi-Fi; Smart IR Wi-Fi; Vents iFan Wi-Fi; Vents iFan Move Wi-Fi | Dedicated `extract_fan` profile |
| `0x0D00` | VENTS Arc Smart / Blauberg O2 Supreme | Vents Arc Smart white/black; Blauberg O2 Supreme white/black | Dedicated `arc` profile |
| `0x0E00` | VENTS TwinFresh Style Wi-Fi | TwinFresh Style Wi-Fi/Frost/mini | OXXIFY.smart 50 is kept as observed relabel evidence on this unit type; Oxxify.smart 30 and 50k remain candidates |
| `0x1100` | VENTS Breezy 160 / Blauberg Freshpoint 160 | Breezy 160/E/Smart; Freshpoint 160 and package variants | Dedicated `breezy` profile. ECONOPRIME Bora 160/Prime wall-length variants are documentary candidates, not parser aliases. |
| `0x1400` | VENTS Breezy Eco 160 / Blauberg Freshpoint Eco 160 | Breezy Eco 160/E; Freshpoint Eco 160 and package variants | Dedicated `breezy` profile |
| `0x1600` | VENTS Breezy 200 / Blauberg Freshpoint 200 | Breezy 200-E/Smart; Freshpoint 200 and package variants | Dedicated `breezy` profile. ECONOPRIME Bora 200/Prime wall-length variants are documentary candidates, not parser aliases. |
| `0x1800` | VENTS Breezy Eco 200 / Blauberg Freshpoint Eco 200 | Breezy Eco 200; Freshpoint Eco 200 | Dedicated `breezy` profile |
| `0x1A00` | VENTO inHome old / TwinFresh Atmo old | VENTO inHome; TwinFresh Atmo | Same `vento` profile |
| `0x1B00` | VENTO inHome 100 / TwinFresh Atmo 100 | VENTO inHome mini/W; TwinFresh Atmo mini/Wi-Fi | Same `vento` profile |
| `0x1C00` | VENTO inHome 160 / TwinFresh Atmo 160 | VENTO inHome W; TwinFresh Atmo Wi-Fi | Same `vento` profile |

No reviewed manufacturer PDF documents device type `7` / parser key `0x0700`.
Rows such as `0x0007` in the source tables are timer/status parameters, not
unit-type values.

### Flexit / Romventilator search-index trail

Issue #86 confirms `Flexit Roomie One WiFi V2` on unit type `0x0300`; the
reported `Romventilator Roomie One WiFi V2` spelling is indexed alongside it.
`Flexit Bodo Supreme` is confirmed on unit type `0x0D00` from a live device
(firmware `0.2 2024-06-24`) that self-reports the unit type and runs the `arc`
profile with no rejected rows. Flexit sells it in a black and a white variant; the
tested unit is the black one. It is a bathroom extract fan rather than a room
ventilator, so it sits outside the Roomie line.
Flexit's catalogue also lists Roomie Dual WiFi V2, Roomie Dual,
Aura One WiFi, and Muto, while its older catalogue includes Roomie One Wifi,
Roomie Dual Wifi, Eq2, O2, and BR100. These names are indexed for discovery,
but only Roomie One is promoted to a confirmed relabel. An independent
compatibility listing groups Blauberg Expert WiFi v2, VENTS TwinFresh WiFi v2,
Flexit Roomie One WiFi v2, and DUKA One S6W/S6BW; this is reseller evidence for
search and triage, not a blanket runtime mapping.

### ECONOPRIME / Econology catalogue research

The live Econology sitemap, dated 2026-07-12 when reviewed, contains 240 URLs
with `ECONOPRIME` in the product path. Most are filters, ducts, plenums,
controllers, or other accessories. The public README indexes the distinct
parent ventilation-unit names while keeping their protocol status separate.

Issue #64 provides BGCP proof for the DF series: the reported
`ECONOPRIME DF270 Connect` returned parameter `0x00B9` as integer `256`
(`0x0100` in this parser), and the existing `vento` profile controlled fixed
presets and manual speed with matching RPM feedback. That observation is enough
to map `0x0100`; it does not automatically map other ECONOPRIME devices.

Issue #109 also reports RECOM 4 SR as parser unit type `0x0100` (firmware
`0.43`). Keep its existing DF270 Vento controls. Expose air temperatures and a
read-only temperature setpoint only after all four probes reply; recognize the
seven reported unsupported optional rows without another Repair. This is
verified against the issue dump fixture, not a live RECOM device, and does not
establish that RECOM and DF270 are the same physical model.

The direct [DF 270 Connect product page](https://www.econology.fr/df-270-connect-econoprime-vmc-double-flux.html)
and manual materially strengthen the physical OEM research. A cross-document
comparison of ECONOPRIME DF27021 and VENTS VUT 270 V5B EC A21 found alignment
on the 300 m³/h class, power/current/noise, EPP cabinet and duct dimensions,
filter arrangement, heat exchanger, A21-style wiring, and optional A22 WiFi
controller. The ECONOPRIME [A22 panel page](https://www.econology.fr/panneau-de-commande-a22-wifi-vmc-double-flux-df-connect-econoprime.html)
also resembles the official VENTS A22 ecosystem. This makes the VENTS model a
targeted `documentary_match`; neither manufacturer explicitly states the
cross-brand relationship or documents a BGCP unit type for it.

It is not a manufacturer-backed BGCP bridge. The official VENTS A21 documents
publish Modbus RTU/TCP (Wi-Fi TCP port 502), and controller value `1` in input
register `37` is not BGCP parameter `0x00B9`. The integration implements that
A21 table as a separate transport and accepts it only after this read-only
identity check. The reported `0x0100`/`vento` behavior remains the runtime
evidence for the specific DF270 Connect device; it does not prove that DF270
and VUT 270 are the same model.

Resilient A21 polling evicts the raw, decoded, and HA-facing value for an
address that is isolated as unavailable. Optional read failures may leave the
device available, but they must not republish a value from an earlier poll.
If any required operational address fails, the poll is rejected and the whole
HA-facing semantic surface remains unknown until the next successful core poll;
new optional values from that rejected poll are not published on their own. The
disabled-by-default aggregate alarm sensor is likewise unknown unless all 53
published alarm bits were decoded in the current cache.

Adjacent A21 RTC time/calendar words and schedule period/end words are written
as one Modbus multi-register request. A rejected request therefore cannot leave
only the first semantic half applied or cached.

The A21 implementation covers the complete published address surface: coils
`0..25`, discrete inputs `0..71`, input registers `0..53`, and holding
registers `0..182`, including multi-register timers, firmware, RTC, engineering
password encoding, and the seven-day schedule. Automatic polling excludes the
three write-only action coils and the engineering password; both remain
available through the typed protocol API. A controller that does not return
`1` from input register `37` is rejected instead of being guessed from its
marketing name.

Two additional groups are worth targeted device captures:

* `DF 180 Flat Connect` (`DFF18021`) and `DF 350 Connect` (`DF35021`) link the
  same first-party DF Connect application guide, which explicitly names the
  Blauberg Home app. No reviewed source gives either model a BGCP unit type.
* A cross-document comparison of the ECONOPRIME [Bora manual](https://www.econology.fr/media/attachment/file_pdf/notice_utilisateur_bora.pdf)
  and Blauberg Freshpoint manuals found the same 160/200 duct sizes,
  440/550/700/1000 mm wall variants, performance tables, Pro/Prime VOC/CO2
  sensor package, Wi-Fi provisioning (`FAN:` plus a 16-character ID, default
  `11111111`), and application behavior. This suggests a potential
  protocol-family lead; neither manufacturer identifies Bora as
  Freshpoint/Breezy or documents Bora's `0x00B9`. Bora 160 and Bora 200 variants
  are therefore candidates near `0x1100` and `0x1600`, respectively, and stay
  outside the parser-facing display name.

Other current ECONOPRIME product families are indexed for search but excluded
from runtime mapping on current evidence:

| Family | Reviewed names | Current protocol evidence |
| -- | -- | -- |
| A14 / A21 / Modbus | Zephyr 240 S/A14, Zephyr 240 S Connect/A21, Zephyr 270 V R/Connect R, Zephyr 550 V PH Connect R | A14/A21 controller variants or explicit Modbus RTU/TCP/IP; no BGCP unit type |
| PremAIR / GatePass | URC 250, URHF 150/200, URHFCF 150/200, URH 350 | PremAIR application and GatePass bridge; no BGCP evidence |
| Local/IR only in reviewed manuals | Zephyr 100 S, Airion 100/150 | no compatible local-network protocol documented |

### TwinFresh Style Wi-Fi / TwinFresh Atmo notes

The 2026 TwinFresh "Smart House" PDFs for Style Wi-Fi and Style Wi-Fi mini
appear to be the same document. They document the same UDP framing, port 4000,
special command bytes, and Vento-family parameter map used by the `vento`
profile. They add useful model and capability lists that are easier to review
separately from the side-by-side table below.

Compared with the B133 Vento guide, the TwinFresh table has the same parameter
IDs except for one documentation omission: B133 explicitly lists `0x0044`
(manual fan speed), while the TwinFresh table still references parameter 68
from speed mode `255` but does not include its own `0x0044` row. The shared
`vento` profile keeps `0x0044` because both document the manual speed mode path.

Documented unit type values from parameter `0x00B9`:

| Value | Hex response | PDF model text | Code status |
| -- | -- | -- | -- |
| 3 | `0x0300` | TwinFresh Expert RW1-50 V.2 / RW1-85 V.2 / RW1-100 V.2 | `Vento Expert A50-1/A85-1/A100-1 W V.2`; V.3 aliases only |
| 4 | `0x0400` | TwinFresh Expert Duo RW1-30 V.2 | `Vento Expert Duo A30-1 W V.2` |
| 5 | `0x0500` | TwinFresh Expert RW-30 V.2 | `Vento Expert A30 W V.2` |
| 14 | `0x0E00` | TwinFresh Style | `Vents TwinFresh Style Wi-Fi`, plus Style/Frost/mini/Oxxify aliases |
| 26 | `0x1A00` | TwinFresh Atmo (old) | `VENTO inHome old / TwinFresh Atmo old` |
| 27 | `0x1B00` | TwinFresh Atmo 100 | `VENTO inHome 100`, plus inHome mini and Atmo mini aliases |
| 28 | `0x1C00` | TwinFresh Atmo 160 | `VENTO inHome 160`, plus Atmo 160 aliases |

Parameters documented by the TwinFresh PDF that are not currently exposed:

| Parameter | Functions | Description | Reason |
| -- | -- | -- | -- |
| 0x012A | R/W/RW | Restore fan speed settings for all modes to factory defaults | destructive reset; not needed for normal HA control |
| 0x032A | R/W/RW | Enable Boost mode in passive ventilation mode, only for TF Atmo | Atmo-only capability not yet modelled |
| 0x032B | R/W/RW | Passive ventilation mode, only for TF Atmo; higher priority than parameter 0x00B7 | Atmo-only capability not yet modelled |

The TwinFresh PDF marks the preset fan speed parameters `0x003A` through
`0x003F` and the filter replacement timer setup parameter `0x0063` as available
for TwinFresh Style Wi-Fi, TwinFresh Style Wi-Fi Frost, TwinFresh Style Wi-Fi
mini, and TwinFresh Expert RW1-50 V.3.

The integration now also exposes the documented Vento/TwinFresh weekly
schedule rows `0x0072` (`weekly_schedule_state`) and `0x0077`
(`weekly_schedule_setup`) plus the RTC rows `0x006F` (`rtc_time`) and
`0x0070` (`rtc_date`) for device-clock visibility and synchronization.
The schedule speed byte uses the same base speed values as the schedule setup
row (`0` standby, `1` low, `2` medium, `3` high). A Vento-family response at
`0x0306=03` is therefore treated as `schedule_speed=high`, not as a beeper
state. The Vento/TwinFresh table does not document a beeper row at `0x0306`.

### Home Assistant control and clock behavior

Capabilities are profile-dependent. A21 setup checks input register `37 == 1`;
A21 Modbus is not interchangeable with BGCP. Timer selection needs `0x0007`,
raw airflow selection needs `0x00B7`, and weekly schedules need `0x0072`/`0x0077`.

Silent manual-speed mode is an optional VENTO/TwinFresh configuration setting.
It maps HA presets to manual percentages while preserving device-side humidity,
relay, and analog-voltage auto-boost triggers, including configured thresholds.
Already-on manual-speed changes use only the quiet manual speed register;
entering manual mode can beep once. Airflow/direction changes still require the
airflow command and batch the current manual speed into the same write. They
may beep and do not add opportunistic RTC rows while already in manual mode.
After HA restarts, an already-active silent preset restores the HA facade without
sending a duplicate write. Zero percentage keeps the unit on at zero manual
speed; silent presets use deterministic low/medium/high fallback percentages
when the device does not report configurable setpoints.

Freshpoint/Breezy airflow value `3` is `extract`. HA's built-in direction has
only forward/reverse, so extract is exposed through the airflow Select instead.
For balanced modes with separate supply/extract setpoints, HA percentage
averages both setpoints as a single-value UI compromise, not measured fan speed.
Other unknown airflow values remain `Unknown airflow <value>`.

Automatic clock sync is enabled by default and can be disabled in reconfigure.
Checks run every five minutes and write only for drift exceeding one minute from
HA local time. On OS/Supervised installs, Supervisor must report the host clock
as NTP synchronized; Core/container installs have no Supervisor quality signal.
Startup discovery stays read-only and defers standalone RTC correction. Periodic
standalone correction rereads RTC immediately before writing and skips unavailable
fresh state. An RTC read that fails to decode (including a device weekday that
does not follow ISO 1=Monday..7=Sunday) is logged and skipped, never failing the
coordinator update; device clock comparison ignores the weekday. After a Modbus
transport failure the client is closed so the next poll reconnects first (the
A21 accepts a single TCP client). Silent manual mode suppresses standalone
automatic correction; explicit `sync_device_clock` remains available and may beep.
Already-audible writes may batch drifted RTC rows; failed RTC writes do not suppress retries.

Entries migrated by 1.2.16/1.2.17 use config-entry version 2. Before downgrading
to 1.2.15, delete and re-add integration entries or restore a full HA backup:
older code cannot load migrated entries.

### Breezy / Freshpoint Eco notes

The 2025 Breezy Eco and Freshpoint manuals are relabels of the same protocol
document: the parameter table is materially identical and only the marketing
names differ. They diverge from the base `vento` profile enough to use a
dedicated `breezy` profile instead of enabling every row as a Vento feature:
Breezy/Freshpoint adds CO2/VOC/screen/heater rows, while Vento has several
sensor rows that these manuals do not document.

The separate Freshpoint product datasheet and user manual cover both 160 and
200 sizes, standard and Pro sensor packages, and L055/L07/L1 wall-length
variants. Both standard and Pro units have relative-humidity and four built-in
temperature sensors (outdoor, supply, exhaust inlet, and exhaust outlet). Only
the Pro package has the tVOC/CO2eq air-quality sensor; `L07` describes the
700 mm wall-length package, not a different sensor set.

The Freshpoint Smart Home guide limits each packet to 256 bytes. Full profile
polls contain more registers than one response can safely carry on every
firmware. A valid but incomplete response previously counted as success and
could leave omitted fields stale. The implementation therefore sends at most 12
read parameters per bulk request, records returned parameters separately from
explicitly unsupported (`0xFD`) parameters, and retries only omitted parameters
individually. `0xFD` means the controller answered but did not provide fresh
data for that row: unsupported required rows fail the read, and unsupported
optional rows are cleared and excluded from subsequent optional polls.

The standard and Pro variants share one unit type, and real Freshpoint 160-E
reports before 1.2.17 showed the fan/control rows working while humidity,
temperature, CO2, VOC, alarm, schedule, or airflow rows could stay absent. The
Breezy/Freshpoint poll therefore treats only `0x0001` (`state`), `0x0002`
(`speed`), and `0x0044` (`man_speed`) as fatal for coordinator availability.
Quick polling includes those same control proof rows. Missing optional rows are
retried once and then put into a ten-poll retry backoff. A soft omission of CO2
(`0x0027`) or RPM (`0x004A`/`0x004B`) retains its last valid value for three
consecutive requested-read misses, then clears it on the fourth. Each poll
requesting an omitted row counts once, including polls that skip the individual
retry during backoff; bulk and individual attempts are not separate misses.
A successful read resets that row's count. Cold-start misses remain unknown.
The shared bound also applies to filter countdown (`0x0064`), device search
(`0x007C`), firmware (`0x0086`), assigned/current Wi-Fi IP (`0x009C`/`0x00A3`),
and unit type (`0x00B9`), which previously shared unbounded retention.
Explicit unsupported (`0xFD`) or malformed rows clear immediately, and
permanently unsupported optional rows remain hidden. Automatic
weekly-schedule cache loading waits until `0x0072`
(`weekly_schedule_state`) reports `on` or `off`; if that row is unavailable,
setup/reload avoids probing all 28 `0x0077` schedule records. Identity rows such
as `0x00B9` (`unit_type`) survive three consecutive requested-read soft misses,
but expire on the fourth like other preserved rows. For the Vento profile, soft-missing control rows `0x0001`, `0x0002`,
and `0x0044` retain their last known values and retry next poll without backoff.
Other optional rows and other profiles keep their existing clearing/backoff policy.
Retained control values are display-only evidence: fan commands require a
successful targeted read before accepting them as unchanged or confirmed.
This requirement survives quick polls that do not request the retained row,
and failed polls mark cached controls unconfirmed. Confirmation reads only the
parameters used by a command: power-off does not depend on manual speed.
The manual-speed number entity uses the same targeted-confirmation policy.
Malformed control values and explicit rejections clear the cache; a changed
unit type or firmware also clears controls inherited from the previous identity.
Both identity rows are decoded before controls in the same response. Poll
accounting and transport commands share the lock so concurrent writes cannot
replace a poll response before its parameter IDs are consumed.

A captured TwinFresh Style Wi-Fi (`0x0E00`, firmware `0.3 2021-10-04`) returns
a four-byte `0x0064`: minute, hour, then little-endian 16-bit days. Issue #101
reports the same model's firmware `0.5 2024-07-10` responding with that row;
until its raw capture arrives, accepting it is an evidence-backed format
inference rather than a second physical capture. Issue #115 reports a returned
but undecodable countdown on TwinFresh Expert (`0x0300`, firmware
`0.9 2024-07-08`), consistent with the same four-byte layout; its raw payload
has not yet been supplied. The Vento profile therefore selects the decoder by
returned width: three bytes retain the 181-day limit, four bytes use a
little-endian 16-bit day count with a 365-day limit. Both enforce minute/hour
bounds; Breezy/Freshbox still require four bytes. The filter setpoint (`0x0063`)
remains exactly two bytes, the timer counter (`0x000B`) three, and machine hours
(`0x007E`) four. Soft omissions preserve a
previously decoded filter countdown for three consecutive requested-read
misses, clearing it on the fourth; an explicit unsupported or malformed row
clears it immediately.
Initialization reads firmware before the first full poll. The captured full/quick
cycle is replayed by `tests/test_twinfresh_capture.py`; identity/IP values are
redacted, and operational payload bytes are preserved.

BGCP write-only action rows (filter reset `0x0065`, alarm reset `0x0080`, and
extract-fan factory reset/Wi-Fi apply commands) can be omitted from a valid
device response. A checked FUNC `0x06` response acknowledges these actions;
an explicit unsupported row, conflicting echo, malformed packet or no response
still fails. Readable rows in the same write must still echo the requested
value and decode successfully. A21 uses separate Modbus write acknowledgments
and does not require action-coil readback.

Rejected requested read rows now enter the same raw-value Repair diagnostics
as direct parser calls. To capture an undecodable `0x0064`, open the EcoVent
Repair under Home Assistant Settings → System → Repairs and review its
prefilled issue, or download the integration's diagnostics and find
`rejected_device_values` / `0x0064` / `raw_samples`. Only the value bytes are
needed; do not share a complete packet containing credentials or device IDs.

Schedule cache reads use the documented day/period selector for all four slots.
Only a complete, validated day replaces its cache entry. An incomplete day keeps
the prior complete entry (or remains unavailable when none exists) and retries on
the normal ten-update cadence, including when the weekly schedule is off.
For HA-visible regressions, run `python tests/ha_issue100_smoke.py` and
`python tests/ha_issues101_102_smoke.py` in an environment with Home Assistant
installed (validated with `2026.6.0.dev0`). The latter replays the captured
four-byte countdown under the reported 0.5 identity through production polling
and HA entities. It checks cold-start recovery, twelve consecutive soft-missing
full polls, bounded individual retries, and malformed/unsupported invalidation.
Each schedule slot is omitted in turn: an empty cache retries only at updates
10 and 20, recovers all seven days, and retains complete days through later
partial reads. Neither harness sends network traffic. The latter accepts
`--source-root /path/to/checkout --case firmware|filter|schedule` for full-source
baseline comparisons; all three cases fail against unmodified `495ccd0`.
The issue #100 harness uses real coordinator updates, entity listeners, and the
HA state machine with captured values and controlled omissions. Each of the three
control rows is checked across 26 accelerated cycles with bulk and individual
recovery. It also checks failed command confirmation, offline recovery,
empty/unrelated replies, wrong device IDs, invalid checksums, malformed controls,
and explicit rejections. Schedule and Repairs side effects are excluded from this
focused test.

`python tests/ha_issue100_smoke.py --baseline b72970a` substitutes the old polling
handlers for comparison. With state/speed absent from bulk replies, the old
handlers produce 22 blank cycles (11 minutes at the default interval); the current
handlers preserve the displayed value and accept the changed value on the next
full poll. This is deterministic fault injection, not a measurement of natural
packet-loss frequency or a 13-minute wall-clock soak.

Retaining a control value does not satisfy poll liveness: at least one requested row must be received,
and an explicit rejection still clears the value. Targeted reads remain all-required and bypass
optional poll backoff. The response parser keeps the current `0xFF` high-byte
page until another page marker changes it, as required by the guide's packet
example. Fixed-width rows, including one-byte enums/scalars, identity fields,
and structured multi-byte values, are decoded only when their response value
has the documented byte count. Malformed rows remain reportable as unknown and cannot install invalid decoded
values; malformed Vento control rows additionally clear the cached control value. Explicitly variable-width rows,
such as the alarm list and observed filter countdown variants, retain their own
format validation. The extract-fan three-byte BOOST/SILENT counters are
little-endian totals in seconds, not the component-byte time format used by
other profiles.

Documented unit type values from parameter `0x00B9`:

| Value | Hex response | Breezy PDF text | Freshpoint PDF text | Code status |
| -- | -- | -- | -- | -- |
| 17 | `0x1100` | Breezy 160 | Freshpoint 160 | `Breezy 160`, plus Freshpoint/Breezy 160-E aliases, `breezy` profile |
| 20 | `0x1400` | Breezy Eco 160 | Freshpoint Eco 160 | `Breezy Eco 160`, plus Freshpoint Eco 160 aliases, `breezy` profile |
| 22 | `0x1600` | Breezy 200 | Freshpoint 200 | `Breezy 200`, plus Freshpoint/Breezy 200-E aliases, `breezy` profile |
| 24 | `0x1800` | Breezy Eco 200 | Freshpoint Eco 200 | `Breezy Eco 200 / Freshpoint Eco 200`, `breezy` profile |

Implemented Breezy/Freshpoint-specific parameters:

| Parameter | Code field | Functions | Description | HA exposure |
| -- | -- | -- | -- | -- |
| 0x0011 | `co2_sensor_state` | R/W/RW | CO2 sensor-based control | switch |
| 0x001A | `co2_treshold` | R/W/RW/INC/DEC | CO2 threshold setting | number |
| 0x001F | `outdoor_temperature` | R | Current outdoor air temperature | sensor |
| 0x0020 | `supply_temperature` | R | Current supply air temperature downstream of the reheater | sensor |
| 0x0021 | `exhaust_in_temperature` | R | Current exhaust air temperature at the inlet | sensor |
| 0x0022 | `exhaust_out_temperature` | R | Current exhaust air temperature at the outlet | sensor |
| 0x0027 | `co2` | R | Current indoor CO2 level | sensor |
| 0x0068 | `heater_state` | R/W/RW | Heater control | switch |
| 0x0072 | `weekly_schedule_state` | R/W/RW | Weekly schedule enabled | switch |
| 0x0077 | `weekly_schedule_setup` | R/W/RW | Weekly schedule day editor | One HA schedule entity with a more-info weekly schedule editor |
| 0x007F | `alarm_list` | R | List of current alarms/warnings | diagnostic sensor |
| 0x0081 | `heater_status` | R | Heater status | diagnostic sensor |
| 0x0084 | `air_quality_status` | R | Air quality status: RH, CO2, reserved, reserved, VOC | diagnostic sensor |
| 0x0129 | `recovery_efficiency` | R | Recovery efficiency | sensor |
| 0x0306 | `schedule_speed` | R | Current speed in schedule mode | diagnostic sensor |
| 0x030B | `frost_protection_status` | R | Frost protection status | diagnostic sensor |
| 0x0315 | `voc_sensor_state` | R/W/RW | Air quality sensor-based VOC control | switch |
| 0x031F | `voc_treshold` | R/W/RW/INC/DEC | Air quality sensor VOC setpoint | number |
| 0x0320 | `voc` | R | Current air quality level VOC | sensor |
| 0x0400 | `screen_brightness` | R/W/RW/INC/DEC | Screen backlight brightness, manual | number |
| 0x0401 | `beeper` | R/W/RW | Activation of the sound emitter | select |
| 0x0402 | `screen_backlight_mode` | R/W/RW | Screen backlight mode | disabled-by-default select |
| 0x0403 | `screen_temperature_source` | R/W/RW/INC/DEC | Temperature sensor shown on the device screen | disabled-by-default select |
| 0x0404 | `screen_air_quality_source` | R/W/RW/INC/DEC | Air quality sensor shown on the device screen | disabled-by-default select |
| 0x0405 | `screen_display_mode` | R/W/RW/INC/DEC | Display of time or temperature/humidity on the screen | disabled-by-default select |
| 0x0406 | `screen_standby_time_state` | R/W/RW | Display time in standby mode | disabled-by-default switch |
| 0x0407 | `screen_display_state` | R/W/RW | Enabling/disabling all screen display | disabled-by-default select |
| 0x0408 | `screen_off_start_time` | R/W/RW | Start time for turning off screen display | disabled-by-default diagnostic sensor |
| 0x0409 | `screen_off_end_time` | R/W/RW | End time for turning off screen display | disabled-by-default diagnostic sensor |

The Breezy/Freshpoint manuals extend `0x0002` and schedule speed values to five
speed modes. The `breezy` profile exposes those fan presets as `low`, `medium`,
`high`, `speed_4`, `speed_5`, and `manual`. Its speed setpoint rows use direct
10-100 percent values, while the older Vento rows keep their legacy 0-255 scale.

Parameter `0x012A` (restore all fan speed modes to factory defaults) remains
unexposed because it is a destructive reset. Wi-Fi SSID/password/encryption rows
remain intentionally unexposed for credential safety.

### Smart Wi-Fi / iFan extract-fan profile (`0x0600`)

Implemented from [Smart Wi-Fi connection guide B168-1EN-01](https://blaubergventilatoren.net/download/smart-wi-fi-manual-8533.pdf).
The guide uses the same UDP/BGCP framing and port 4000 as the Vento-family
manuals, but its parameter table is a distinct extract-fan map. Unit type
parameter `0x00B9` identifies these devices as `0x0600`. The same profile also
tracks manufacturer relabels for Blauberg Smart IR Wi-Fi, Vents iFan Wi-Fi, and
Vents iFan Move Wi-Fi. No working manufacturer PDF URL for the iFan connection
guide has been added yet; the known Smart Wi-Fi guide remains the verified
source document for this profile.

| Parameter | Code field | Source | Functions | Description | Size |
| -- | -- | -- | -- | -- | -- |
| 0x0001 | `state` | PDF | R/W/RW | Fan On/Off | 1 |
| 0x0002 | `battery_status` | PDF | R | Battery status | 1 |
| 0x0003 | `all_day_mode` | PDF | R/W/RW | 24 hours mode selection | 1 |
| 0x0004 | `fan1_speed` | PDF | R | Current fan speed (rpm) | 2 |
| 0x0005 | `boost_status` | PDF | R/W/RW | BOOST mode On/Off | 1 |
| 0x0006 | `boost_timer_countdown` | PDF | R | Current BOOST timer countdown in seconds | 3 |
| 0x0007 | `timer_status` | PDF | R | Current status of the built-in timer | 1 |
| 0x0008 | `humidity_status` | PDF | R | Current status of fan operation by humidity sensor | 1 |
| 0x000A | `temperature_status` | PDF | R | Current status of fan operation by temperature sensor | 1 |
| 0x000B | `motion_status` | PDF | R | Current status of fan operation by motion sensor | 1 |
| 0x000C | `relay_status` | PDF | R | Current status of fan operation by signal from an external switch | 1 |
| 0x000D | `interval_ventilation_status` | PDF | R | Current status of fan operation in interval ventilation mode | 1 |
| 0x000E | `silent_mode_status` | PDF | R | Current status of fan operation in SILENT mode | 1 |
| 0x000F | `humidity_sensor_state` | PDF | R/W/RW | Permission of operation based on humidity sensor readings | 1 |
| 0x0011 | `temperature_sensor_state` | PDF | R/W/RW | Permission of operation based on temperature sensor readings | 1 |
| 0x0012 | `motion_sensor_state` | PDF | R/W/RW | Permission of operation based on motion sensor readings | 1 |
| 0x0013 | `relay_sensor_state` | PDF | R/W/RW | Permission of operation based on signal from an external switch | 1 |
| 0x0014 | `humidity_treshold` | ynsgnr/blauberg-assistant | R/W/RW | Humidity Sensor Trigger Point | 1 |
| 0x0016 | `temperature_treshold` | ynsgnr/blauberg-assistant | R/W/RW | Temperature Sensor Trigger Point | 1 |
| 0x0018 | `max_speed_setpoint` | PDF | R/W/RW/INC/DEC | Max speed setpoint | 1 |
| 0x001A | `silent_speed_setpoint` | PDF | R/W/RW/INC/DEC | Silent speed setpoint | 1 |
| 0x001B | `interval_ventilation_speed_setpoint` | PDF | R/W/RW/INC/DEC | Interval ventilation speed setpoint | 1 |
| 0x001D | `interval_ventilation_state` | PDF | R/W/RW | Interval ventilation mode activation | 1 |
| 0x001E | `silent_mode_state` | PDF | R/W/RW | Silent mode activation | 1 |
| 0x001F | `silent_mode_start_time` | PDF | R/W/RW | Silent Mode start time in seconds | 3 |
| 0x0020 | `silent_mode_end_time` | PDF | R/W/RW | Silent Mode end time in seconds | 3 |
| 0x0021 | `rtc_time` | PDF | R/W/RW | Current time of the fan internal clock in seconds | 3 |
| 0x0023 | `boost_time` | PDF | R/W/RW/INC/DEC | Turn-off delay timer/BOOST setpoint | 1; wire codes `0`, `2`, `3`, `4`, `6` mean 0, 5, 15, 30, 60 minutes |
| 0x0024 | `turn_on_delay_timer` | PDF | R/W/RW/INC/DEC | Turn-on delay timer setpoint | 1; wire codes `0`, `1`, `2` mean 0, 2, 5 minutes |
| 0x0025 | `factory_reset` | PDF | W | Resetting parameters to factory settings | 1 |
| 0x002E | `humidity` | ynsgnr/blauberg-assistant | R | Current humidity sensor value | 1 |
| 0x0031 | `temperature` | ynsgnr/blauberg-assistant | R | Current temperature sensor value | 1 |
| 0x007C | `device_search` | PDF | R | Device search on the local Ethernet network | 16 |
| 0x0086 | `firmware` | PDF | R | Controller base firmware version and date | 6 |
| 0x009C | `wifi_assigned_ip` | PDF | R/W/RW | IP address assigned to Wi-Fi module | 4 |
| 0x00A0 | `wifi_apply_and_quit` | PDF | W | Apply new Wi-Fi parameters and quit Wi-Fi module Setup Mode | 1 |
| 0x00A3 | `current_wifi_ip` | PDF | R | Current Wi-Fi module IP address | 4 |
| 0x00B9 | `unit_type` | PDF | R | Unit type | 2 |

The Smart Wi-Fi PDF also documents editable Wi-Fi SSID/password/encryption,
subnet mask, gateway, DHCP mode, and channel parameters. The integration keeps
those out of the profile because it does not expose Wi-Fi reconfiguration and
should not read or store Wi-Fi credentials.

### Freshbox 100 WiFi / Micra 100 WiFi notes

The Freshbox 100 WiFi and Micra 100 WiFi PDFs are matching "Smart Home"
connection guides for the same AHU parameter family. They use the same BGCP/UDP
framing, default password, port 4000, special commands, checksum rules, unit
type value, and parameter table. This is an air-handling-unit parameter map
rather than a Vento/TwinFresh/Breezy relabel, so it is handled through the
dedicated `freshbox` profile.

Documented unit type from parameter `0x00B9`:

| PDF value | Parser value | PDF model text | Code status |
| -- | -- | -- | -- |
| `0x0002` | `0x0200` | Freshbox 100 WiFi / Micra 100 WiFi | `freshbox` profile, conservative HA exposure; Freshbox/Micra ERV/E/E1/E2 variants are aliases |

Freshbox rows that overlap useful HA concepts. The current `freshbox` profile
keeps basic fan/filter/timer parsing separate from Vento/Breezy; the rows below
are the normative exposure policy for this profile.

[Issue #120](https://github.com/gody01/ecovent_v2/issues/120) reports the
following behavior confirmed by the reporter on a real VENTS Micra ERV2 100
WiFi (unit type `0x0200`, profile `freshbox`, local UDP). These are
requirements for the integration, checked by the automated oracles
[`tests/test_issue120_entities.py`](tests/test_issue120_entities.py) and
[`tests/test_issue120_protocol.py`](tests/test_issue120_protocol.py); the
tests are not a live-hardware claim.

| Area | Measurable requirement |
| -- | -- |
| `0x0018` temperature setpoint | One raw byte, integer 15–30 °C, step 1 °C, no scaling. Freshbox exposes the writable number only: no read-only `temperature_setpoint` sensor may appear beside it, while non-Freshbox profiles keep their existing read-only sensor. |
| `0x0068` heater state | Ordinary regulation switch with protocol values `0` off, `1` on, `2` invert. Ordinary Home Assistant control writes only `off`/`on`; `invert` is documented but not written. |
| `0x0081` heater status | Actual heating, not regulation control: `heater_state` on with `heater_status` off is a normal state and must be shown as such. |
| `0x00B6` electric-heater blowing | Generic blowing diagnostic for preheating or reheating; the entity name must not claim preheater-only coverage. |
| Four temperature probes | `0x001F` outdoor, `0x0020` supply, `0x0021` exhaust inlet, `0x0022` exhaust outlet remain exposed as today; this fix does not change probe visibility. |
| Estimated recovery efficiency | Display clamped to 0–100% with one decimal place; missing probe values or `abs(exhaust_in - outdoor) < 0.1 °C` at the one-decimal resolution stay unknown. |
| Availability | VENTS Micra ERV2 100 WiFi (issue #120) never answers `0x0006`: quick poll `000B003200330081008300A100B6` omits it, required availability parameter is `0x0002` only, and a missing `0x0006` never marks the device unavailable. |
| Boost | No new selectable Boost mode; `0x0032` remains read-only external Boost switch status. |

Reporter-tested evidence covers `0x0068` values off/on, raw one-byte `0x0018`
reads and writes, and `0x00B6` blowing status. The `invert` value `2`, the
physical external Boost input, full timer-mode control, and writes of
individual per-speed setpoints were not tested on this unit and are not
claimed as supported behavior.

| Parameter | Functions | Description | Notes |
| -- | -- | -- | -- |
| 0x0002 | R/W/RW/INC/DEC | Speed mode 1-5 | exposed as `speed_1` through `speed_5`; `off` is parameter `0x0001`, and this PDF row has no manual `0xFF` mode |
| 0x0003 | R/W/RW/INC/DEC | Maximum speed number | 3 or 5 speed configuration |
| 0x0006 | R | Boost-mode status | Same ID as Vento boost status, compatible status meaning; optional in Freshbox polls and never required for availability (#120) |
| 0x0008 | R/W/RW/INC/DEC | Timer mode speed | Different from extract-fan humidity status at same ID |
| 0x0009 | R/W/RW/INC/DEC | Timer setpoint minutes | Freshbox-specific timer setup |
| 0x000A | R/W/RW/INC/DEC | Timer setpoint hours | Freshbox-specific timer setup |
| 0x000D | R/W/RW/INC/DEC | Room temperature setpoint in timer mode | Freshbox-specific temperature control |
| 0x0014 | R/W/RW | BOOST switch control | Same ID as Vento relay sensor activation, different semantics |
| 0x0015 | R/W/RW | Fire alarm sensor control | Freshbox-specific safety input |
| 0x0018 | R/W/RW/INC/DEC | Room temperature setpoint in normal mode | Same ID as extract-fan max speed setpoint, different semantics; exposed on Freshbox as a writable number: raw byte, 15–30 °C, step 1 °C (#120) |
| 0x001D | R/W/RW/INC/DEC | Temperature sensor selected for room-temperature control | Freshbox-specific enum |
| 0x001E | R | Current room-control temperature | Signed tenths-of-degree value |
| 0x001F | R | Current intake air temperature at the unit inlet | Signed tenths-of-degree value |
| 0x0020 | R | Current supply air temperature at the unit outlet | Signed tenths-of-degree value |
| 0x0021 | R | Current extract air temperature at the unit inlet | Signed tenths-of-degree value |
| 0x0022 | R | Current exhaust air temperature at the unit outlet | Signed tenths-of-degree value |
| 0x0032 | R | Current Boost switch status | Same ID as Vento relay status, different semantics; read-only external Boost input status, not a selectable Boost mode (#120) |
| 0x0033 | R | Current fire alarm sensor status | Freshbox-specific binary status |
| 0x0036 | R/W/RW/INC/DEC | Minimum supply fan speed | Freshbox-specific speed bound |
| 0x0037 | R/W/RW/INC/DEC | Minimum extract fan speed | Freshbox-specific speed bound |
| 0x0040 | R/W/RW/INC/DEC | Supply fan speed in Speed 4 mode | Freshbox five-speed extension |
| 0x0041 | R/W/RW/INC/DEC | Extract fan speed in Speed 4 mode | Freshbox five-speed extension |
| 0x0042 | R/W/RW/INC/DEC | Supply fan speed in Speed 5 mode | Freshbox five-speed extension |
| 0x0043 | R/W/RW/INC/DEC | Extract fan speed in Speed 5 mode | Freshbox five-speed extension |
| 0x0045 | R/W/RW/INC/DEC | Fan speed while blowing electric heaters | Heater-specific speed |
| 0x0046 | R/W/RW/INC/DEC | Supply fan speed in BOOST mode | Boost-specific speed |
| 0x0047 | R/W/RW/INC/DEC | Extract fan speed in BOOST mode | Boost-specific speed |
| 0x0060 | R/W/RW/INC/DEC | Main heater type | Freshbox-specific enum |
| 0x0067 | R/W/RW/INC/DEC | Boost turn-on delay setpoint | Freshbox-specific delay |
| 0x0068 | R/W/RW | Temperature control in normal mode | Same ID as Breezy heater control, different semantics; ordinary control writes only off/on, protocol value 2 (invert) untested (#120) |
| 0x006A | R | TE5 temperature | Signed tenths-of-degree value |
| 0x0073 | R | Weekly schedule speed | Freshbox-specific schedule status |
| 0x0074 | R | Weekly schedule temperature setup | Freshbox-specific schedule status |
| 0x0093 | R | Wi-Fi module presence | Diagnostic only |
| 0x00A1 | R | Wi-Fi access-point connection status | Diagnostic only |
| 0x00B6 | R | Electric heater blowing status | Generic preheat/reheat electric-heater blowing diagnostic, not preheater-specific (#120) |
| 0x00F0 | R/W/RW/INC/DEC | Recirculation damper | Only for units with recirculation |
| 0x0111 | R | Control device type | Freshbox control-panel metadata |
| 0x0112 | R | Control panel firmware version/date | Freshbox control-panel metadata |
| 0x0400 | R/W/RW | Button backlight brightness setpoint | Range 0-80 maps to 20-100% |
| 0x0401 | R/W/RW | Circuit-board sound generator | Only off/on in this PDF |
| 0x0402 | R/W/RW | Backlight mode selection | Static/dynamic, not Breezy auto/manual/toggle |

The Freshbox guide also documents Wi-Fi SSID/password/encryption, DHCP, DNS,
gateway, and setup-mode commands. Those rows remain intentionally out of scope
for HA exposure for the same credential-safety reasons as the other profiles.

### Arc Smart / O2 Supreme notes

Implemented from [Arc Smart Smart House CO2 connection guide](https://ventilation-system.com/download/arc-smart-manual-21863.pdf)
and [O2 Supreme Smart Home connection guide B255-1EN-01](https://blaubergventilatoren.net/download/o2-supreme-manual-15274.pdf).
Both guides use the same BGCP/UDP framing, default password, port 4000, special
commands, checksum rules, unit type value, and parameter table. This table is
not a Vento/Freshbox fan-control table: neither guide documents the normal
`0x0001` unit on/off row or `0x0002` speed-mode row. The current `arc` profile
therefore exposes these devices as a read-focused environmental/status family
plus the explicit mode toggles and airflow setpoints documented in the PDFs.

Documented unit type from parameter `0x00B9`:

| PDF value | Parser value | PDF model text | Code status |
| -- | -- | -- | -- |
| `13` | `0x0D00` | Arc Smart / O2 Supreme | `arc` profile; Vents Arc Smart and Blauberg O2 Supreme white/black variants are aliases |

Implemented Arc Smart / O2 Supreme parameters:

| Parameter | Code field | Functions | Description | HA exposure |
| -- | -- | -- | -- | -- |
| 0x0006 | `boost_status` | R/W/RW | Boost mode | switch |
| 0x0007 | `timer_status` | R | Current status of the built-in timer | diagnostic sensor |
| 0x000B | `timer_counter` | R | Current timer countdown | diagnostic sensor |
| 0x000F | `humidity_sensor_state` | R/W/RW | Humidity sensor operating permission | select |
| 0x0019 | `humidity_treshold` | R/W/RW/INC/DEC | Humidity setpoint | number |
| 0x0021 | `room_temperature` | R | Room temperature | sensor |
| 0x0024 | `battery_voltage` | R | Battery voltage | diagnostic sensor |
| 0x0025 | `humidity` | R | Humidity | sensor |
| 0x004B | `fan1_speed` | R | Current fan speed | diagnostic sensor |
| 0x0066 | `boost_time` | R/W/RW/INC/DEC | Boost timer setpoint | number |
| 0x007C | `device_search` | R | Device search on the local Ethernet network | discovery/internal |
| 0x0083 | `low_battery_status` | R | Low battery warning indicator | diagnostic binary sensor |
| 0x0085 | `cloud_server_state` | R | Cloud server connection state | diagnostic binary sensor |
| 0x0086 | `firmware` | R | Controller base firmware version and date | device info |
| 0x00A3 | `current_wifi_ip` | R | Current Wi-Fi module IP address | diagnostic sensor |
| 0x00B9 | `unit_type` | R | Unit type | model/profile selection |
| 0x0304 | `humidity_status` | R | Current humidity over-setpoint status | diagnostic binary sensor |
| 0x030D | `all_day_mode` | R/W/RW | 24 hours mode selection | switch |
| 0x030E | `light_status` | R | Light sensor status | diagnostic binary sensor |
| 0x030F | `motion_status` | R | Motion sensor status | diagnostic binary sensor |
| 0x0310 | `interval_ventilation_status` | R | Interval ventilation status | diagnostic binary sensor |
| 0x0311 | `silent_mode_status` | R | Silent mode status | diagnostic binary sensor |
| 0x0312 | `air_quality_status` | R | Air quality status | diagnostic sensor |
| 0x0313 | `light_sensor_state` | R/W/RW | Light sensor-based control | switch |
| 0x0314 | `motion_sensor_state` | R/W/RW | Motion sensor-based control | switch |
| 0x0315 | `air_quality_sensor_state` | R/W/RW | Air quality sensor-based control | select |
| 0x0316 | `interval_ventilation_state` | R/W/RW | Interval ventilation mode activation | switch |
| 0x0317 | `silent_mode_state` | R/W/RW | Silent mode activation | switch |
| 0x0318 | `silent_mode_start_time` | R/W/RW | Start of Silent mode | disabled-by-default diagnostic sensor |
| 0x0319 | `silent_mode_end_time` | R/W/RW | End of Silent mode | disabled-by-default diagnostic sensor |
| 0x031A | `humidity_airflow` | R/W/RW | Airflow when the humidity sensor is triggered | select |
| 0x031B | `motion_light_airflow` | R/W/RW | Airflow when the motion/light sensor is triggered | select |
| 0x031C | `air_quality_airflow` | R/W/RW | Airflow when the air quality sensor is triggered | select |
| 0x031D | `interval_ventilation_airflow` | R/W/RW | Airflow during interval ventilation | select |
| 0x031E | `all_day_airflow` | R/W/RW | Airflow in 24 hour mode | select |
| 0x031F | `air_quality_treshold` | R/W/RW/INC/DEC | Air quality threshold setting | number |
| 0x0320 | `air_quality` | R | Current air quality level | sensor |
| 0x0321 | `light_level` | R | Illuminance from the built-in light sensor, in lux | sensor |
| 0x0323 | `temperature_status` | R | Temperature sensor status | diagnostic binary sensor |
| 0x0324 | `temperature_sensor_state` | R/W/RW | Temperature sensor-based control | switch |
| 0x0325 | `temperature_treshold` | R/W/RW/INC/DEC | Temperature threshold setting, 18–36 °C | number |
| 0x032F | `temperature_airflow` | R/W/RW | Airflow when the temperature sensor is triggered | select |

`0x0321` is not described in the vendor PDFs. Both guides number parameters in
decimal and hex and step straight from `800/0x0320` to `803/0x0323`, so `0x0321`
and `0x0322` are omitted from the published table; this device answers `0x0321`
but not `0x0322`. It was identified on a Flexit Bodo Supreme (unit type `0x0D00`,
firmware `0.2 2024-06-24`) by correlating the register against an independently
controlled ceiling light in the same room. Both transitions landed within one
5-second polling interval of the switch, and the value is independent of
fan speed: it held at 64–66 while the fan ramped from 2340 rpm back down to 540 rpm
at the end of a boost.

The register is exposed with `SensorDeviceClass.ILLUMINANCE` in lux. That was not
obvious from the guides, which express no register in lux at all: the units across
both parameter tables are m3/h, °C, %RH, mV, seconds and "index", and the immediate
neighbour `0x0320` (`air_quality`, same 2-byte size) is documented as `0 - 500 index`.
The unit was settled by measurement rather than by that analogy. Two covering passes
and two phone-torch passes, logged at 1 Hz straight from the register:

| Condition | `0x0321` |
| --- | --- |
| Sensor covered by hand | 1 |
| Unlit room, door closed | 10–11 |
| Ceiling light on | 57–69 |
| Phone torch held close | 1126 and 1593 on two passes |

This rules out a bounded index: the value passes 500 freely, reaches a true zero
when the sensor is occluded, and the two torch passes peak at different values rather
than at a shared plateau, so nothing is saturating. The span is over three decades,
which is illuminance behavior.

A Zigbee illuminance sensor elsewhere in the same room read 21–22 lux unlit and
73–75 lux with the ceiling light on, against 10–11 and 57–69 here. Agreement within
roughly a factor of two across both levels is what two calibrated lux sensors in
different orientations should show, so the values are reported as lux. The absolute
calibration has not been checked against a reference meter at the sensor itself, so
a constant scale factor cannot be excluded.

The Arc/O2 PDFs also document Wi-Fi setup mode, SSID/password/encryption, DHCP,
DNS, gateway, factory reset, and setup apply/discard rows. Those remain intentionally
unexposed for credential safety and because the integration is not a Wi-Fi
provisioning tool.


| Smart Home (Vento) B133-4-1EN-02 |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | Smart Wi-Fi B168-1EN-01 |                                                                   |                                                                                                                                      |              |
| -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| Parameter number [Dec./Hex.]             | Functions        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                     | Possible values                                                                                                                                                                                                                                                                                                                                                                                                                                            | Size [bytes]     |  | Functions                     | Description                                                       | Possible values                                                                                                                      | Size [bytes] |
| 1/0x0001                                 | R/W/RW           | Unit On/Of                                                                                                                                                                                                                                                                                                                                                                                                                                      | 0 — Off<br>1 — On<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  | R/W/RW                        | Fan On/Of                                                         | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 2/0x0002                                 | R/W/RW/INC/DEC   | Speed number                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1 – Speed 1<br>2 – Speed 2<br>3 – Speed 3<br>255 – manual speed setting mode (see parameter 68)                                                                                                                                                                                                                                                                                                                                                            | 1                |  | R                             | Battery status                                                    | 0-discharged (absent)<br>1-normal rate of charge                                                                                     | 1            |
| 3/0x0003                                 |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | 24 hours mode selection                                           | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 4/0x0004                                 |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R                             | Current fan speed (rpm)                                           | 0...6000 RPM                                                                                                                         | 2            |
| 5/0x0005                                 |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | BOOST mode On/Off                                                 | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 6/0x0006                                 | R                | Boost mode status                                                                                                                                                                                                                                                                                                                                                                                                                               | 0 – Off<br>1 – On                                                                                                                                                                                                                                                                                                                                                                                                                                          | 1                |  | R                             | Current BOOST timer countdown in seconds                          | 0...86400 seconds                                                                                                                    | 3            |
| 7/0x0007                                 | R/W/RW/INC/DEC   | „Timer“ mode (see parameters 770 and 771)                                                                                                                                                                                                                                                                                                                                                                                                       | 0 – Off<br>1 – Night mode<br>2 – „Party“ mode                                                                                                                                                                                                                                                                                                                                                                                                              | 1                |  | R                             | Current status of the built-in timer                              | 0-Off<br>1-On                                                                                                                        | 1            |
| 8/0x0008                                 |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R                             | Current status of fan operation by humidity sensor                | 0-Off<br>1-On 1                                                                                                                      | 1            |
| 10/0x000A                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R                             | Current status of fan operation by temperature sensor             | 0-Off<br>1-On                                                                                                                        | 1            |
| 11/0x000B                                | R                | Current countdown of the „Timer“ mode                                                                                                                                                                                                                                                                                                                                                                                                           | Byte 1 – seconds (0…59)<br>Byte 2 – minutes (0…59)<br>Byte 3 – hours (0…23)                                                                                                                                                                                                                                                                                                                                                                                | 3                |  | R                             | Current status of fan operation by motion sensor                  | 0-Off<br>1-On                                                                                                                        | 1            |
| 12/0x000C                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R                             | Current status of fan operation by signal from an external switch | 0-Off<br>1-On                                                                                                                        | 1            |
| 13/0x000D                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R                             | Current status of fan operation in interval ventilation mode      | 0-Off<br>1-On                                                                                                                        | 1            |
| 14/0x000E                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R                             | Current status of fan operation in SILENT mode                    | 0-Off 1-On                                                                                                                           | 1            |
| 15/0x000F                                | R/W/RW           | Humidity sensor activation                                                                                                                                                                                                                                                                                                                                                                                                                      | 0 – Off<br>1 – On<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  | R/W/RW                        | Permission of operation based on humidity sensor readings         | 0-Off<br>1-in automatic mode<br>2-in manual mode                                                                                     | 1            |
| 17/0x0011                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Permission of operation based on temperature sensor readings      | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 18/0x0012                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Permission of operation based on motion sensor readings           | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 19/0x0013                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Permission of operation based on signal from an external switch   | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 20/0x0014                                | R/W/RW           | Relay sensor activation                                                                                                                                                                                                                                                                                                                                                                                                                         | 0 – Off<br>1 – On<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 22/0x0016                                | R/W/RW           | 0–10 V\* sensor activation                                                                                                                                                                                                                                                                                                                                                                                                                      | 0 – Off<br>1 – On<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 24/0x0018                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW/INC/DEC                | Max speed setpoint                                                | 30...100 %                                                                                                                           | 1            |
| 25/0x0019                                | R/W/RW/INC/DEC   | Humidity threshold setpoint                                                                                                                                                                                                                                                                                                                                                                                                                     | 40…80 RH%                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 26/0x001A                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW/INC/DEC                | Silent speed setpoint                                             | 30...100 %                                                                                                                           | 1            |
| 27/0x001B                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW/INC/DEC                | Interval ventilation speed setpoint                               | 30...100 %                                                                                                                           | 1            |
| 29/0x001D                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Interval ventilation mode activation                              | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 30/0x001E                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Silent mode activation                                            | 0-Off<br>1-On<br>2-Invert                                                                                                            | 1            |
| 31/0x001F                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Silent Mode start time in seconds                                 | 0...86400 seconds                                                                                                                    | 3            |
| 32/0x0020                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Silent Mode end time in seconds                                   | 0...86400 seconds                                                                                                                    | 3            |
| 33/0x0021                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW                        | Current time of the fan internal clock in seconds                 | 0...86400 seconds                                                                                                                    | 3            |
| 35/0x0023                                |                  |                                                                                                                                                                                                                                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                            |                  |  | R/W/RW/INC/DEC                | Turn-off delay timer/BOOST setpoint                               | 0-Off<br>2-5 minutes<br>3-15 minutes<br>4-30 minutes<br>6-60 minutes                                                                 | 1            |
| 36/0x0024                                | R                | Current RTC battery voltage                                                                                                                                                                                                                                                                                                                                                                                                                     | 0…5000 mV                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 2                |  | R/W/RW/INC/DEC                | Turn-on delay timer setpoint                                      | 0-Off<br>1-2 minutes<br>2-5 minutes                                                                                                  | 1            |
| 37/0x0025                                | R                | Current humidity                                                                                                                                                                                                                                                                                                                                                                                                                                | 0…100 RH%                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 1                |  | W                             | Resetting parameters to factory settings                          | Any byte                                                                                                                             | 1            |
| 45/0x002D                                | R                | Current 0–10 V\* sensor signal value                                                                                                                                                                                                                                                                                                                                                                                                            | 0…100 %                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 50/0x0032                                | R                | Current relay sensor state                                                                                                                                                                                                                                                                                                                                                                                                                      | 0 – Off<br>1 – On                                                                                                                                                                                                                                                                                                                                                                                                                                          | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 58/0x003A                                | R/W/RW/INC/DEC   | Supply fan speed in 1st speed mode\*\*                                                                                                                                                                                                                                                                                                                                                                                                          | 10…255                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 59/0x003B                                | R/W/RW/INC/DEC   | Exhaust fan speed in 1st speed mode\*\*                                                                                                                                                                                                                                                                                                                                                                                                         | 10…255                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 60/0x003C                                | R/W/RW/INC/DEC   | Supply fan speed in 2nd speed mode\*\*                                                                                                                                                                                                                                                                                                                                                                                                          | 10…255                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 61/0x003D                                | R/W/RW/INC/DEC   | Exhaust fan speed in 2nd speed mode\*\*                                                                                                                                                                                                                                                                                                                                                                                                         | 10…255                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 62/0x003E                                | R/W/RW/INC/DEC   | Supply fan speed in 3rd speed mode\*\*                                                                                                                                                                                                                                                                                                                                                                                                          | 10…255                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 63/0x003F                                | R/W/RW/INC/DEC   | Exhaust fan speed in 3rd speed mode\*\*                                                                                                                                                                                                                                                                                                                                                                                                         | 10…255                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 68/0x0044                                | R/W/RW/INC/DEC   | Speed of the fans in the manual speed setting mode                                                                                                                                                                                                                                                                                                                                                                                              | 0…255                                                                                                                                                                                                                                                                                                                                                                                                                                                      | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 74/0x004A                                | R                | Fan 1 speed                                                                                                                                                                                                                                                                                                                                                                                                                                     | 0…5000 rpm                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 2                |  |                               |                                                                   |                                                                                                                                      |              |
| 75/0x004B                                | R                | Fan 2 speed                                                                                                                                                                                                                                                                                                                                                                                                                                     | 0…5000 rpm                                                                                                                                                                                                                                                                                                                                                                                                                                                 | 2                |  |                               |                                                                   |                                                                                                                                      |              |
| 99/0x0063                                | R/W/RW/INC/DEC   | Filter replacement timer setup\*\*                                                                                                                                                                                                                                                                                                                                                                                                              | 70…365 days                                                                                                                                                                                                                                                                                                                                                                                                                                                | 2                |  |                               |                                                                   |                                                                                                                                      |              |
| 100/0x0064                               | R                | Timer countdown to filter replacement                                                                                                                                                                                                                                                                                                                                                                                                           | Byte 1 – minutes (0…59)<br>Byte 2 – hours (0…23)<br>Byte 3 – days (0…181)                                                                                                                                                                                                                                                                                                                                                                                  | 3                |  |                               |                                                                   |                                                                                                                                      |              |
| 101/0x0065                               | W                | Reset timer countdown to filter replacement                                                                                                                                                                                                                                                                                                                                                                                                     | Any byte                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 102/0x0066                               | R/W/RW/INC/DEC   | Setpoint of the Boost mode deactivation delay                                                                                                                                                                                                                                                                                                                                                                                                   | 0…60 minutes                                                                                                                                                                                                                                                                                                                                                                                                                                               | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 111/0x006F                               | R/W/RW           | RTC time                                                                                                                                                                                                                                                                                                                                                                                                                                        | Byte 1 – RTC seconds (0…59)<br>Byte 2 – RTC minutes (0…59)<br>Byte 3 – RTC hours (0…23)                                                                                                                                                                                                                                                                                                                                                                    | 3                |  |                               |                                                                   |                                                                                                                                      |              |
| 112/0x0070                               | R/W/RW           | RTC calendar                                                                                                                                                                                                                                                                                                                                                                                                                                    | Byte 1 – RTC number (1…31)<br>Byte 2 – RTC day of the week (1…7)<br>Byte 3 – RTC month (1…12)<br>Byte 4 – RTC year (0…99)                                                                                                                                                                                                                                                                                                                                  | 4                |  |                               |                                                                   |                                                                                                                                      |              |
| 114/0x0072                               | R/W/RW           | "Weekly schedule" mode                                                                                                                                                                                                                                                                                                                                                                                                                          | 0 — Off<br>1 — On<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 119/0x0077                               | R/W/RW           | Schedule setup In the read request you should use special command 0xFE and specify the size of the 0x02 parameter value required for selecting the necessary day of the week and time period number. The write request and the controller response use all the 6 bytes. The first time period always starts at 00:00 while the start of each following period begins at the end of the previous one. The final time period always ends at 24:00 | Byte 1 – day of the week:<br>0 – all days (write only)<br>1 – Monday<br>2 – Tuesday<br>3 – Wednesday<br>4 – Thursday<br>5 – Friday<br>6 – Saturday<br>7 – Sunday<br>8 – Mon…Fri (write only)<br>9 – Sat…Sun (write only)<br><br>Byte 2 – period number:<br>1…4<br><br>Byte 3 – speed number:<br>0 – standby<br>1…3<br><br>Byte 4 – reserved:<br>any byte<br><br>Byte 5 – minutes to end of period:<br>0…59<br><br>Byte 6 – hours to end of period:<br>0…23 | 6                |  |                               |                                                                   |                                                                                                                                      |              |
| 124/0x007C                               | R                | Device search on the local network, ID                                                                                                                                                                                                                                                                                                                                                                                                          | Text („0…9“, „A…F“)                                                                                                                                                                                                                                                                                                                                                                                                                                        | 16               |  | R                             | Device search on the local Ethernet network                       | Text („0…9“, „A…F“)                                                                                                                  | 16           |
| 125/0x007D                               | R/W/RW           | Device password                                                                                                                                                                                                                                                                                                                                                                                                                                 | Text („0…9“, „a…z“, „A…Z“)                                                                                                                                                                                                                                                                                                                                                                                                                                 | 0–8              |  |                               |                                                                   |                                                                                                                                      |              |
| 126/0x007E                               | R                | Machine hours                                                                                                                                                                                                                                                                                                                                                                                                                                   | Byte 1 – minutes (0…59)<br>Byte 2 – hours (0…23)<br>Byte 3 and Byte 4 – days (0…65535)                                                                                                                                                                                                                                                                                                                                                                     | 4                |  |                               |                                                                   |                                                                                                                                      |              |
| 128/0x0080                               | W                | Reset alarms                                                                                                                                                                                                                                                                                                                                                                                                                                    | Any byte                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 131/0x0083                               | R                | Alarm/warning indicator                                                                                                                                                                                                                                                                                                                                                                                                                         | 0 – No<br>1 – alarm (highest priority)<br>2 – warning                                                                                                                                                                                                                                                                                                                                                                                                      | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 133/0x0085                               | R/W/RW           | Cloud server operation permission                                                                                                                                                                                                                                                                                                                                                                                                               | 0 – Off<br>1 – On<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 134/0x0086                               | R                | Controller base firmware version and date                                                                                                                                                                                                                                                                                                                                                                                                       | Byte 1 – firmware version (major)<br>Byte 2 – firmware version (minor)<br>Byte 3 – day<br>Byte 4 – month<br>Byte 5 and Byte 6 – year                                                                                                                                                                                                                                                                                                                       | 6                |  | R                             | Controller base firmware version and date                         | Byte 1 – firmware version (major)<br>Byte 2 – firmware version (minor)<br>Byte 3 – day<br>Byte 4 – month<br>Byte 5 and Byte 6 – year | 6            |
| 135/0x0087                               | W                | Restore factory settings                                                                                                                                                                                                                                                                                                                                                                                                                        | Any byte                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 136/0x0088                               | R                | Filter replacement indicator                                                                                                                                                                                                                                                                                                                                                                                                                    | 0 – filter replacement not required<br>1 – replace filter                                                                                                                                                                                                                                                                                                                                                                                                  | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 148/0x0094                               | R/W/RW/INC/DEC   | Wi-Fi operation mode                                                                                                                                                                                                                                                                                                                                                                                                                            | 1 – Client<br>2 – Access Point                                                                                                                                                                                                                                                                                                                                                                                                                             | 1                |  | R/W/RW                        | Wi-Fi operation mode                                              | 1 – Client<br>2 – Access Point                                                                                                       | 1            |
| 149/0x0095                               | R/W/RW           | Wi-Fi name in Client mode                                                                                                                                                                                                                                                                                                                                                                                                                       | Text                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1…32             |  | R/W/RW                        | Wi-Fi name in Client mode                                         | Text                                                                                                                                 | 1…32         |
| 150/0x0096                               | R/W/RW           | Wi-Fi password                                                                                                                                                                                                                                                                                                                                                                                                                                  | Text                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 8…64             |  | R/W/RW                        | Wi-Fi password                                                    | Text                                                                                                                                 | 8…64         |
| 153/0x0099                               | R/W/RW           | Wi-Fi data encryption type                                                                                                                                                                                                                                                                                                                                                                                                                      | 48 – OPEN<br>50 – WPA_PSK<br>51 – WPA2_PSK<br>52 – WPA_WPA2_PSK                                                                                                                                                                                                                                                                                                                                                                                            | 1                |  | R/W/RW                        | Wi-Fi data encryption type                                        | 48 – OPEN<br>50 – WPA_PSK<br>51 – WPA2_PSK<br>52 – WPA_WPA2_PSK                                                                      | 1            |
| 154/0x009A                               | R/W/RW/INC/DEC   | Wi-Fi frequency channel                                                                                                                                                                                                                                                                                                                                                                                                                         | 1…13                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                |  | R/W/RW                        | Wi-Fi frequency channel                                           | 1…13                                                                                                                                 | 1            |
| 155/0x009B                               | R/W/RW           | Wi-Fi module DHCP                                                                                                                                                                                                                                                                                                                                                                                                                               | 0 – STATIC<br>1 – DHCP<br>2 – Invert                                                                                                                                                                                                                                                                                                                                                                                                                       | 1                |  | R/W/RW                        | Wi-Fi module DHCP                                                 | 0 – STATIC<br>1 – DHCP<br>2 – Invert                                                                                                 | 1            |
| 156/0x009C                               | R/W/RW           | IP address assigned to Wi-Fi module                                                                                                                                                                                                                                                                                                                                                                                                             | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                                                                                                                                                                                                                                                                                                                                             | 4                |  | R/W/RW                        | IP address assigned to Wi-Fi module                               | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                       | 4            |
| 157/0x009D                               | R/W/RW           | Wi-Fi module subnet mask                                                                                                                                                                                                                                                                                                                                                                                                                        | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                                                                                                                                                                                                                                                                                                                                             | 4                |  | R/W/RW                        | Wi-Fi module subnet mask                                          | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                       | 4            |
| 158/0x009E                               | R/W/RW           | Wi-Fi module main gateway                                                                                                                                                                                                                                                                                                                                                                                                                       | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                                                                                                                                                                                                                                                                                                                                             | 4                |  | R/W/RW                        | Wi-Fi module main gateway                                         | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                       | 4            |
| 160/0x00A0                               | W                | Apply new Wi-Fi parameters and quit Setup Mode                                                                                                                                                                                                                                                                                                                                                                                                  | Any byte                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                |  | W                             | Apply new Wi-Fi parameters and quit Setup Mode                    | Any byte                                                                                                                             | 1            |
| 162/0x00A2                               | W                | Discard new Wi-Fi parameters and quit Setup Mode                                                                                                                                                                                                                                                                                                                                                                                                | Any byte                                                                                                                                                                                                                                                                                                                                                                                                                                                   | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 163/0x00A3                               | R                | Current Wi-Fi module IP address                                                                                                                                                                                                                                                                                                                                                                                                                 | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                                                                                                                                                                                                                                                                                                                                             | 4                |  | R                             | Current Wi-Fi module IP address                                   | Byte 1 – 0…255, Byte 2 – 0…255, Byte 3 – 0…255, Byte 4 – 0…255                                                                       | 4            |
| 183/0x00B7                               | R/W/RW/INC/DEC   | Ventilator operation mode                                                                                                                                                                                                                                                                                                                                                                                                                       | 0 – ventilation<br>1 – heat recovery<br>2 – supply                                                                                                                                                                                                                                                                                                                                                                                                         | 1                |  | R/W/RW/INC/DEC                | Fan rotation direction                                             | 0 – ventilation<br>1 – regeneration<br>2 – supply<br>3 – extract                                                                     | 1            |
| 184/0x00B8                               | R/W/RW/INC/DEC   | 0–10 V\* sensor threshold setpoint                                                                                                                                                                                                                                                                                                                                                                                                              | 5…100 %                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 185/0x00B9                               | R                | Unit type                                                                                                                                                                                                                                                                                                                                                                                                                                       | 3 – VENTO Expert A50-1 W V.<br>2 VENTO Expert A85-1 W V.2 VENTO Expert A100-1 W V.2<br>4 – VENTO Expert Duo A30-1 W V.2<br>5 – VENTO Expert A30 W V.2                                                                                                                                                                                                                                                                                                      | 2                |  | R                             | Unit type                                                         | (not documented)                                                                                                                     | 2            |

Note: the Vento/TwinFresh guide documents only the three values shown in the
left-hand table. The Breezy Eco Smart House guide documents `3 – extract` for
the Breezy/Freshpoint family, so the integration maps that value only in the
`breezy` protocol profile instead of treating one family table as universal.
Freshpoint product documents describe separate balanced ventilation/heat
recovery operation and exhaust-only operation, so `extract` is not folded back
into the `ventilation`/Home Assistant `forward` direction state.

Freshpoint/Breezy balanced modes may expose separate supply and extract fan
setpoints while Home Assistant's built-in fan percentage is a single scalar. The
integration currently reports the average of the available supply/extract
setpoints for those balanced modes as a UI compromise, not as a physical RPM or
protocol-level measurement.

| 252/0x00FC                               | (not documented) | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                           | (not documented) |  |                               |                                                                   |                                                                                                                                      |              |
| 253/0x00FD                               | (not documented) | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                           | (not documented) |  |                               |                                                                   |                                                                                                                                      |              |
| 254/0x00FE                               | (not documented) | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                           | (not documented) |  |                               |                                                                   |                                                                                                                                      |              |
| 255/0x00FF                               | (not documented) | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                | (not documented)                                                                                                                                                                                                                                                                                                                                                                                                                                           | (not documented) |  |                               |                                                                   |                                                                                                                                      |              |
| 770/0x0302                               | R/W/RW           | Night mode timer setpoint                                                                                                                                                                                                                                                                                                                                                                                                                       | Byte 1 – minutes (0…59)<br>Byte 2 – hours (0…23)                                                                                                                                                                                                                                                                                                                                                                                                           | 2                |  |                               |                                                                   |                                                                                                                                      |              |
| 771/0x0303                               | R/W/RW           | „Party“ mode timer setpoint                                                                                                                                                                                                                                                                                                                                                                                                                     | Byte 1 – minutes (0…59)<br>Byte 2 – hours (0…23)                                                                                                                                                                                                                                                                                                                                                                                                           | 2                |  |                               |                                                                   |                                                                                                                                      |              |
| 772/0x0304                               | R                | Humidity sensor status                                                                                                                                                                                                                                                                                                                                                                                                                          | 0 – below setpoint<br>1 – over setpoint                                                                                                                                                                                                                                                                                                                                                                                                                    | 1                |  |                               |                                                                   |                                                                                                                                      |              |
| 773/0x0305                               | R                | 0–10 V\* sensor status                                                                                                                                                                                                                                                                                                                                                                                                                          | 0 – below setpoint<br>1 – over setpoint                                                                                                                                                                                                                                                                                                                                                                                                                    | 1                |  |                               |                                                                   |                                                                                                                                      |

*Available for all models except VENTO Expert A30 W V.2 
**Available for VENTO Expert A50-1 W V.3

# Build report: ZIL-131-only PC modpack

Source zip entries: ['zil130g.pak', 'pc.pak', 'xbox_one.pak', 'playstation_4.pak']

Preset: removed Truck `z130g` sections: 1
Preset: removed Truck `z4502` sections: 1
Preset: removed Truck `z130_am` sections: 1
Preset: removed Truck `z130g_am` sections: 1

## Forbidden-token scan of kept XMLs

- Clean (no references to dropped trucks/wheels/suspensions).

## Resulting sizes

| Pak | Files before | Files after | Size before | Size after |
|---|---:|---:|---:|---:|
| `zil130g.pak` | 136 | 53 | 30.5 MiB | 7.0 MiB |
| `pc.pak` | 148 | 79 | 185.4 MiB | 89.3 MiB |
| xbox_one.pak / playstation_4.pak | 159.2 MiB / 164.0 MiB | 0 | - | 0 (dropped) |

Outer zip: `dist/zil131_only_pc.zip` = **96.1 MiB** (source was 537.3 MiB)

## Kept ZIL-131 (z4327) content in zil130g.pak

- `classes/customization_presets/customization_preset.xml` (901 B)
- `classes/engines/e_zil130.xml` (1.1 KiB)
- `classes/gearboxes/gearboxes_zil130.xml` (2.0 KiB)
- `classes/suspensions/s_zil4327.xml` (1.5 KiB)
- `classes/trucks/addons/z130_snorkel.xml` (519 B)
- `classes/trucks/addons/zil130_bak.xml` (903 B)
- `classes/trucks/addons/zil130_balonu.xml` (910 B)
- `classes/trucks/addons/zil130_bort_short.xml` (2.3 KiB)
- `classes/trucks/addons/zil130_bort_short_bydka.xml` (2.5 KiB)
- `classes/trucks/addons/zil130_exhaust.xml` (689 B)
- `classes/trucks/addons/zil130_zapaska2.xml` (741 B)
- `classes/trucks/addons/zil131_kung.xml` (1.5 KiB)
- `classes/trucks/addons/zil131_tank.xml` (823 B)
- `classes/trucks/addons/zil131_zapaska.xml` (696 B)
- `classes/trucks/trailers/pricep_zil130.xml` (6.3 KiB)
- `classes/trucks/trailers/pricep_zil130_cist.xml` (5.1 KiB)
- `classes/trucks/z130_tuning/zil130_diff_lock_default.xml` (487 B)
- `classes/trucks/z4327.xml` (18.0 KiB)
- `classes/trucks/z_stuff/stuff_bobblehead_joker4.xml` (1.0 KiB)
- `classes/trucks/z_stuff/stuff_dog4.xml` (1.4 KiB)
- `classes/trucks/z_stuff/stuff_hula_girl4.xml` (1.6 KiB)
- `classes/trucks/z_stuff/stuff_masha4.xml` (1.0 KiB)
- `classes/wheels/wheels_zil4327.xml` (1,001 B)
- `classes/wheels/wheels_zil4327a.xml` (1.0 KiB)
- `classes/wheels/wheels_zil4327b.xml` (1.2 KiB)
- `classes/wheels/wheels_zil4327c.xml` (1,010 B)
- `classes/wheels/zil_wheel_pr.xml` (388 B)
- `classes/winches/winches_130_trucks.xml` (2.1 KiB)
- `prebuild/meshes/trucks_trailers_pricep_zil130` (4.0 MiB)
- `prebuild/meshes/trucks_trailers_pricep_zil130_cist` (2.9 MiB)
- `prebuild/meshes/trucks_z4327` (3.7 MiB)
- `prebuild/meshes/trucks_zil_addons_zil130_bak` (100.6 KiB)
- `prebuild/meshes/trucks_zil_addons_zil130_balonu` (125.9 KiB)
- `prebuild/meshes/trucks_zil_addons_zil130_bort_short` (1.0 MiB)
- `prebuild/meshes/trucks_zil_addons_zil130_bort_short_bydka` (1.3 MiB)
- `prebuild/meshes/trucks_zil_addons_zil130_exhaust` (9.8 KiB)
- `prebuild/meshes/trucks_zil_addons_zil130_zapaska2` (407.3 KiB)
- `prebuild/meshes/trucks_zil_addons_zil131_kung` (899.7 KiB)
- `prebuild/meshes/trucks_zil_addons_zil131_tank` (379.2 KiB)
- `prebuild/meshes/trucks_zil_addons_zil131_zapaska` (194.2 KiB)
- `prebuild/meshes/wheels_zil4327_rim` (131.8 KiB)
- `prebuild/meshes/wheels_zil4327_rim2` (131.8 KiB)
- `prebuild/meshes/wheels_zil4327_rim3` (323.9 KiB)
- `prebuild/meshes/wheels_zil4327_rim4` (132.5 KiB)
- `prebuild/meshes/wheels_zil4327_tire` (147.9 KiB)
- `prebuild/meshes/wheels_zil4327_tire2` (621.9 KiB)
- `prebuild/meshes/wheels_zil4327_tire3` (932.3 KiB)
- `prebuild/meshes/wheels_zil4327_tire4` (977.0 KiB)
- `prebuild/meshes/wheels_zil_wheel_pr` (472.5 KiB)
- `texts/strings_english.str` (6.1 KiB)
- `texts/strings_russian.str` (6.4 KiB)
- `ui/textures/Z4327.png` (24.7 KiB)
- `ui/textures/shopImgZ4327.png` (177.4 KiB)

## Unresolved Mesh= references (assumed base-game meshes)

- `classes/trucks/addons/z130_snorkel.xml` -> `trucks/international_loadstar_1700_tuning/international_loadstar_1700_snorkel_1`
- `classes/trucks/trailers/pricep_zil130.xml` -> `landmarks/trailer_sideboard_2_lmk`
- `classes/trucks/trailers/pricep_zil130_cist.xml` -> `landmarks/trailer_sideboard_2_lmk`
- `classes/trucks/z4327.xml` -> `env/engine_default`
- `classes/trucks/z4327.xml` -> `trucks/arrows/step_310e_arrow_02`
- `classes/trucks/z4327.xml` -> `trucks/arrows/voron_ae4380_arrow_01`
- `classes/trucks/z4327.xml` -> `trucks/arrows/step_310e_arrow_01`
- `classes/trucks/z4327.xml` -> `landmarks/step_310e_01_lmk`
- `classes/trucks/z_stuff/stuff_bobblehead_joker4.xml` -> `trucks/addons/stuff_bobblehead_joker`
- `classes/trucks/z_stuff/stuff_dog4.xml` -> `trucks/addons/stuff_dog`
- `classes/trucks/z_stuff/stuff_hula_girl4.xml` -> `trucks/addons/stuff_hula_girl`
- `classes/trucks/z_stuff/stuff_masha4.xml` -> `trucks/addons/stuff_masha`

## Kept sounds (6)

- `sounds/131/engine_heavy.wav` (1.3 MiB)
- `sounds/131/zil_offroad_idle.wav` (497.3 KiB)
- `sounds/131a/zil_offroad_heavy.wav` (367.0 KiB)
- `sounds/131a/zil_offroad_low.wav` (258.6 KiB)
- `sounds/131a/zil_offroad_start.wav` (160.0 KiB)
- `sounds/zil_stop.wav` (381.4 KiB)

Dropped sounds (9):

- `sounds/131/zil_offroad_high.wav` (779.5 KiB)
- `sounds/131/zil_offroad_start.wav` (169.8 KiB)
- `sounds/131a/zil_offroad_high.wav` (388.7 KiB)
- `sounds/131a/zil_offroad_idle.wav` (431.0 KiB)
- `sounds/zil_heavy.wav` (260.8 KiB)
- `sounds/zil_high.wav` (217.4 KiB)
- `sounds/zil_idle.wav` (6.0 MiB)
- `sounds/zil_low.wav` (19.1 MiB)
- `sounds/zil_start.wav` (235.3 KiB)

## Kept textures (73 of 133)

- `prebuild/textures/pct/131_kamaz_wheel_offroad__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/131_wheel__d_a.pct` (1.0 MiB)
- `prebuild/textures/pct/131_zil131__d.pct` (2.7 MiB)
- `prebuild/textures/pct/131_zil131__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/131_zil131_blue__d.pct` (2.7 MiB)
- `prebuild/textures/pct/131_zil131_orange__d.pct` (2.7 MiB)
- `prebuild/textures/pct/131_zil131_red__d.pct` (2.7 MiB)
- `prebuild/textures/pct/131_zil131_yellow__d.pct` (2.7 MiB)
- `prebuild/textures/pct/131_zil_wheel_offroad__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/b130_bed__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b130_bed__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/b130_wheel__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/b130_wheel__n.pct` (170.8 KiB)
- `prebuild/textures/pct/b431510_bed__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_bed__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/b431510_blue2__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_cabin__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_cabin__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_chassis__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_chassis__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/b431510_orange__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_red__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_windows__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/b431510_yellow__d.pct` (2.7 MiB)
- `prebuild/textures/pct/ballons__d.pct` (2.7 MiB)
- `prebuild/textures/pct/ballons__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/prib130_mph.pct` (1.3 MiB)
- `prebuild/textures/pct/prib130_mph__em_d.pct` (1.3 MiB)
- `prebuild/textures/pct/prib130_mph_em.pct` (1.3 MiB)
- `prebuild/textures/pct/prib130_mph_n.pct` (1.3 MiB)
- `prebuild/textures/pct/prib130_pribor214.pct` (682.8 KiB)
- `prebuild/textures/pct/prib130_pribor214_em.pct` (682.8 KiB)
- `prebuild/textures/pct/prib130_pribor214_n.pct` (512.1 KiB)
- `prebuild/textures/pct/prib130_priborka130.pct` (682.8 KiB)
- `prebuild/textures/pct/prib130_priborka130_n.pct` (682.8 KiB)
- `prebuild/textures/pct/prib130_pribory130.pct` (2.7 MiB)
- `prebuild/textures/pct/prib130_pribory130__em_d.pct` (2.7 MiB)
- `prebuild/textures/pct/prib130_pribory130_n.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_br__d.pct` (341.5 KiB)
- `prebuild/textures/pct/sadko_br__n_d.pct` (341.5 KiB)
- `prebuild/textures/pct/sadko_br__sh_d.pct` (341.5 KiB)
- `prebuild/textures/pct/sadko_frame_addon_tank_small__d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_frame_addon_tank_small__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_frame_addon_tank_small__sh_d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_cab__d.pct` (5.3 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_cab__n_d.pct` (5.3 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_cab__sh_d.pct` (5.3 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_maintainer_small__d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_maintainer_small__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_maintainer_small__sh_d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_maintainer_small_glass__d_a.pct` (341.5 KiB)
- `prebuild/textures/pct/sadko_tuz108_warthog_maintainer_small_glass__sh_d.pct` (341.5 KiB)
- `prebuild/textures/pct/salon_zil_130_int__d_a.pct` (682.8 KiB)
- `prebuild/textures/pct/salon_zil_130_int__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/salon_zil_130_salon__d_a.pct` (2.7 MiB)
- `prebuild/textures/pct/salon_zil_130_salon__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/trailer_817_body__d.pct` (2.7 MiB)
- `prebuild/textures/pct/trailer_817_body__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/trailer_817_chassis__d.pct` (2.7 MiB)
- `prebuild/textures/pct/trailer_817_chassis__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/trailer_817_lights__d.pct` (170.8 KiB)
- `prebuild/textures/pct/trailer_817_tank__d.pct` (2.7 MiB)
- `prebuild/textures/pct/trailer_817_tank__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/trailer_b80_repair__d.pct` (2.7 MiB)
- `prebuild/textures/pct/trailer_b80_repair__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/vuhl__d.pct` (682.8 KiB)
- `prebuild/textures/pct/vuhl__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/zer_gauges_glass__d_a.pct` (341.5 KiB)
- `prebuild/textures/pct/zer_gauges_glass__sh_d.pct` (170.8 KiB)
- `prebuild/textures/pct/zer_mod_truck__d.pct` (5.3 MiB)
- `prebuild/textures/pct/zer_mod_truck__em_d.pct` (5.3 MiB)
- `prebuild/textures/pct/zer_mod_truck__n_d.pct` (5.3 MiB)
- `prebuild/textures/pct/zer_mod_truck__sh_d.pct` (5.3 MiB)

## Dropped textures (60)

- `prebuild/textures/pct/131_zil131_clear__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b130_cabin__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b130_cabin__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/b130_fwheel__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/b130_rwheel__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/b431510_blue__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_blue_new__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_cabin_clear__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_tent__d.pct` (2.7 MiB)
- `prebuild/textures/pct/b431510_tent__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/cist130__d.pct` (682.8 KiB)
- `prebuild/textures/pct/cist130__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/kran_heavy_crane_rus__d.pct` (5.3 MiB)
- `prebuild/textures/pct/kran_heavy_crane_rus__n_d.pct` (5.3 MiB)
- `prebuild/textures/pct/kran_heavy_crane_rus__sh_d.pct` (5.3 MiB)
- `prebuild/textures/pct/kran_heavy_crane_rus_cabel__d.pct` (216.1 KiB)
- `prebuild/textures/pct/kran_heavy_crane_rus_cabel__n_d.pct` (216.1 KiB)
- `prebuild/textures/pct/kran_heavy_crane_rus_cabel__sh_d.pct` (216.1 KiB)
- `prebuild/textures/pct/kran_heavy_crane_rus_glass__d_a.pct` (341.5 KiB)
- `prebuild/textures/pct/kran_heavy_crane_rus_glass__sh_d.pct` (341.5 KiB)
- `prebuild/textures/pct/kuz130__d.pct` (682.8 KiB)
- `prebuild/textures/pct/kuz130__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/kuz130a__d.pct` (58.3 KiB)
- `prebuild/textures/pct/mmz_kuz.pct` (1.0 MiB)
- `prebuild/textures/pct/mmz_kuz_n.pct` (1.0 MiB)
- `prebuild/textures/pct/mmz_odaz__d.pct` (2.7 MiB)
- `prebuild/textures/pct/mmz_odaz__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/mmz_odaz_cist__d.pct` (2.7 MiB)
- `prebuild/textures/pct/mmz_odaz_cist__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/mmz_sedlo__d.pct` (682.8 KiB)
- `prebuild/textures/pct/mmz_sedlo__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/mmz_zap__d.pct` (2.7 MiB)
- `prebuild/textures/pct/mmz_zap__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/sadko_kung131.pct` (682.8 KiB)
- `prebuild/textures/pct/sadko_steklo_kung__d_a.pct` (85.5 KiB)
- `prebuild/textures/pct/salon_zil_130_salon2__d_a.pct` (2.7 MiB)
- `prebuild/textures/pct/salon_zil_130_salon3__d_a.pct` (2.7 MiB)
- `prebuild/textures/pct/tracks_highway_0.33_alpha__s_d.pct` (8.0 KiB)
- `prebuild/textures/pct/tracks_highway_0.33_height__s_d.pct` (8.0 KiB)
- `prebuild/textures/pct/tracks_highway_0_33_alpha__s_d.pct` (8.0 KiB)
- `prebuild/textures/pct/tracks_highway_0_33_height__s_d.pct` (8.0 KiB)
- `prebuild/textures/pct/tracks_highway_double_0.16_alpha__s_d.pct` (15.8 KiB)
- `prebuild/textures/pct/tracks_highway_double_0.16_height__s_d.pct` (15.8 KiB)
- `prebuild/textures/pct/tracks_highway_double_0_16_alpha__s_d.pct` (15.8 KiB)
- `prebuild/textures/pct/tracks_highway_double_0_16_height__s_d.pct` (15.8 KiB)
- `prebuild/textures/pct/trailer_b80_tank__d_a.pct` (2.7 MiB)
- `prebuild/textures/pct/trailer_b80_tank__n_d.pct` (682.8 KiB)
- `prebuild/textures/pct/trucks_mod_scout_cc__d.pct` (5.3 MiB)
- `prebuild/textures/pct/wheel_freightliner_fl120_wheel__d_a.pct` (5.3 MiB)
- `prebuild/textures/pct/wheel_freightliner_fl120_wheel__n_d.pct` (21.3 MiB)
- `prebuild/textures/pct/wheel_freightliner_fl120_wheel__sh_d.pct` (5.3 MiB)
- `prebuild/textures/pct/wheel_rim_small_rear_2__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/wheel_rim_small_rear_2__n_d.pct` (5.3 MiB)
- `prebuild/textures/pct/wheel_rim_small_rear_2__sh_d.pct` (1.3 MiB)
- `prebuild/textures/pct/ya170_wheel__d_a.pct` (1.3 MiB)
- `prebuild/textures/pct/zer_step_310e__d.pct` (2.7 MiB)
- `prebuild/textures/pct/zer_step_310e__em_d.pct` (2.7 MiB)
- `prebuild/textures/pct/zer_step_310e__n_d.pct` (2.7 MiB)
- `prebuild/textures/pct/zer_step_310e__sh_d.pct` (2.7 MiB)
- `prebuild/textures/pct/zer_trucks_step_310e_cab__d.pct` (2.7 MiB)

## Texture references found per kept mesh/XML

- `prebuild/meshes/trucks_trailers_pricep_zil130 [exact stem substrings]` -> b130_wheel__d_a, b130_wheel__n, b431510_bed__d, b431510_bed__n_d, trailer_817_body__d, trailer_817_body__n_d, trailer_817_chassis__d, trailer_817_chassis__n_d, trailer_817_lights__d
- `prebuild/meshes/trucks_trailers_pricep_zil130` -> b130_wheel__d_a, b130_wheel__n, b431510_bed__d, b431510_bed__n_d, trailer_817_body__d, trailer_817_body__n_d, trailer_817_chassis__d, trailer_817_chassis__n_d, trailer_817_lights__d
- `prebuild/meshes/trucks_trailers_pricep_zil130_cist [exact stem substrings]` -> b130_wheel__d_a, b130_wheel__n, trailer_817_tank__d, trailer_817_tank__n_d
- `prebuild/meshes/trucks_trailers_pricep_zil130_cist` -> b130_wheel__d_a, b130_wheel__n, trailer_817_tank__d, trailer_817_tank__n_d
- `prebuild/meshes/trucks_z4327 [exact stem substrings]` -> b431510_blue2__d, b431510_cabin__d, b431510_cabin__n_d, b431510_chassis__d, b431510_chassis__n_d, b431510_orange__d, b431510_red__d, b431510_windows__d_a, b431510_yellow__d
- `prebuild/meshes/trucks_z4327` -> 131_zil131__d, 131_zil131__n_d, 131_zil131_blue__d, 131_zil131_orange__d, 131_zil131_red__d, 131_zil131_yellow__d, b431510_blue2__d, b431510_cabin__d, b431510_cabin__n_d, b431510_chassis__d, b431510_chassis__n_d, b431510_orange__d, b431510_red__d, b431510_windows__d_a, b431510_yellow__d, prib130_mph, prib130_mph_em, prib130_mph_n, prib130_pribor214, prib130_pribor214_em, prib130_pribor214_n, prib130_priborka130, prib130_priborka130_n, prib130_pribory130, prib130_pribory130__em_d, prib130_pribory130_n, sadko_tuz108_warthog_cab__d, sadko_tuz108_warthog_cab__n_d, sadko_tuz108_warthog_cab__sh_d, salon_zil_130_int__d_a, salon_zil_130_int__n_d, salon_zil_130_salon__d_a, salon_zil_130_salon__n_d, zer_gauges_glass__d_a, zer_gauges_glass__sh_d, zer_mod_truck__d, zer_mod_truck__em_d, zer_mod_truck__n_d, zer_mod_truck__sh_d
- `prebuild/meshes/trucks_zil_addons_zil130_bak [exact stem substrings]` -> b431510_chassis__d, b431510_chassis__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_bak` -> b431510_chassis__d, b431510_chassis__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_balonu [exact stem substrings]` -> ballons__d, ballons__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_balonu` -> ballons__d, ballons__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_bort_short [exact stem substrings]` -> b130_bed__d, b130_bed__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_bort_short` -> b130_bed__d, b130_bed__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_bort_short_bydka [exact stem substrings]` -> b130_bed__d, b130_bed__n_d, trailer_b80_repair__d, trailer_b80_repair__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_bort_short_bydka` -> b130_bed__d, b130_bed__n_d, trailer_b80_repair__d, trailer_b80_repair__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_exhaust [exact stem substrings]` -> vuhl__d, vuhl__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_exhaust` -> vuhl__d, vuhl__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_zapaska2 [exact stem substrings]` -> b130_wheel__d_a, b130_wheel__n, b431510_chassis__d, b431510_chassis__n_d
- `prebuild/meshes/trucks_zil_addons_zil130_zapaska2` -> b130_wheel__d_a, b130_wheel__n, b431510_chassis__d, b431510_chassis__n_d
- `prebuild/meshes/trucks_zil_addons_zil131_kung [exact stem substrings]` -> b130_bed__d, b130_bed__n_d
- `prebuild/meshes/trucks_zil_addons_zil131_kung` -> b130_bed__d, b130_bed__n_d, sadko_tuz108_warthog_maintainer_small__d, sadko_tuz108_warthog_maintainer_small__n_d, sadko_tuz108_warthog_maintainer_small__sh_d, sadko_tuz108_warthog_maintainer_small_glass__d_a, sadko_tuz108_warthog_maintainer_small_glass__sh_d
- `prebuild/meshes/trucks_zil_addons_zil131_tank` -> sadko_br__d, sadko_br__n_d, sadko_br__sh_d, sadko_frame_addon_tank_small__d, sadko_frame_addon_tank_small__n_d, sadko_frame_addon_tank_small__sh_d
- `prebuild/meshes/trucks_zil_addons_zil131_zapaska` -> 131_zil131__d, 131_zil131__n_d, 131_zil_wheel_offroad__d_a
- `prebuild/meshes/wheels_zil4327_rim` -> 131_zil_wheel_offroad__d_a
- `prebuild/meshes/wheels_zil4327_rim2` -> 131_zil_wheel_offroad__d_a
- `prebuild/meshes/wheels_zil4327_rim3 [exact stem substrings]` -> b130_wheel__d_a
- `prebuild/meshes/wheels_zil4327_rim3` -> 131_zil_wheel_offroad__d_a, b130_wheel__d_a
- `prebuild/meshes/wheels_zil4327_rim4` -> 131_kamaz_wheel_offroad__d_a
- `prebuild/meshes/wheels_zil4327_tire` -> 131_zil_wheel_offroad__d_a
- `prebuild/meshes/wheels_zil4327_tire2 [exact stem substrings]` -> b130_wheel__d_a
- `prebuild/meshes/wheels_zil4327_tire2` -> b130_wheel__d_a
- `prebuild/meshes/wheels_zil4327_tire3 [exact stem substrings]` -> b130_wheel__d_a
- `prebuild/meshes/wheels_zil4327_tire3` -> b130_wheel__d_a
- `prebuild/meshes/wheels_zil4327_tire4` -> 131_wheel__d_a
- `prebuild/meshes/wheels_zil_wheel_pr [exact stem substrings]` -> b130_wheel__d_a
- `prebuild/meshes/wheels_zil_wheel_pr` -> b130_wheel__d_a
- `classes/trucks/z4327.xml` -> b431510_windows__d_a

## Problems

- None. All internal checks passed.

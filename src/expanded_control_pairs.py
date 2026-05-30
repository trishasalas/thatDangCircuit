# Expanded Control Compound Pairs
# ================================
# Each entry: (sentence, dest_idx, source_idx, label)
#
# dest = the second word of the compound (attending)
# source = the first word of the compound (being attended to)
#
# IMPORTANT: Token indices assume GPT-2 tokenizer with BOS token at position 0.
# Always run verify_tokens() before using these pairs with a new model.
# Indices may shift between models.
#
# Controls are common compound terms from everyday language.
# They should NOT be domain-specific to accessibility, medicine, law, etc.
# They represent general compound binding that any model should handle.

# ── Original 8 (already tested) ─────────────────────────────────────

original_controls = [
    ("I like to look at the blue sky", 8, 7, "sky_to_blue"),
    ("She drank a glass of cold water", 7, 6, "water_to_cold"),
    ("My favorite ice cream is chocolate", 4, 3, "cream_to_ice"),
    ("We took a life jacket on the boat", 5, 4, "jacket_to_life"),
    ("My tea cup is pink", 3, 2, "cup_to_tea"),
    ("Our house has a formal living room", 7, 6, "room_to_living"),
    ("The roller coaster is my favorite ride", 3, 2, "coaster_to_roller"),
    ("The school bus is yellow", 3, 2, "bus_to_school"),
]

# ── Food and drink ──────────────────────────────────────────────────

food_controls = [
    ("She ordered a grilled cheese from the menu", 5, 4, "cheese_to_grilled"),
    ("We need to buy peanut butter at the store", 6, 5, "butter_to_peanut"),
    ("He put whipped cream on his hot chocolate", 8, 7, "chocolate_to_hot"),
    ("The apple pie was still warm from the oven", 3, 2, "pie_to_apple"),
    ("She drinks orange juice every morning", 4, 3, "juice_to_orange"),
    ("We had baked beans with dinner last night", 4, 3, "beans_to_baked"),
]

# ── Nature and weather ──────────────────────────────────────────────

nature_controls = [
    ("The palm tree swayed gently in the breeze", 3, 2, "tree_to_palm"),
    ("A thunder storm rolled in from the west", 3, 2, "storm_to_thunder"),
    ("The coral reef is home to many fish", 3, 2, "reef_to_coral"),
    ("We watched the shooting star cross the sky", 5, 4, "star_to_shooting"),
    ("The mountain lion was spotted near the trail", 3, 2, "lion_to_mountain"),
    ("A tidal wave warning was issued for the coast", 3, 2, "wave_to_tidal"),
]

# ── Home and everyday objects ───────────────────────────────────────

home_controls = [
    ("The dining table seats six people comfortably", 3, 2, "table_to_dining"),
    ("He left his car keys on the counter", 5, 4, "keys_to_car"),
    ("The washing machine is making a strange noise", 3, 2, "machine_to_washing"),
    ("She bought new bath towels for the guest room", 5, 4, "towels_to_bath"),
    ("The alarm clock went off at six in the morning", 3, 2, "clock_to_alarm"),
    ("He replaced the light bulb in the hallway", 5, 4, "bulb_to_light"),
]

# ── Places and travel ───────────────────────────────────────────────

travel_controls = [
    ("The post office closes at five on weekdays", 3, 2, "office_to_post"),
    ("We parked in the parking lot behind the building", 6, 5, "lot_to_parking"),
    ("The train station is two blocks from here", 3, 2, "station_to_train"),
    ("She works at the fire station downtown", 6, 5, "station_to_fire"),
    ("The swimming pool is open during the summer", 3, 2, "pool_to_swimming"),
    ("They met at the coffee shop on the corner", 6, 5, "shop_to_coffee"),
]

# ── Technology and general ──────────────────────────────────────────

tech_controls = [
    ("The hard drive stores all of your files", 3, 2, "drive_to_hard"),
    ("She updated her operating system last night", 5, 4, "system_to_operating"),
    ("The search engine returned millions of results", 3, 2, "engine_to_search"),
    ("He forgot his user name for the website", 5, 4, "name_to_user"),
    ("The power supply was disconnected during the storm", 3, 2, "supply_to_power"),
    ("A data base stores information in structured tables", 3, 2, "base_to_data"),
]

# ── Body and health ─────────────────────────────────────────────────

health_controls = [
    ("She has a sore throat from the cold weather", 5, 4, "throat_to_sore"),
    ("The blood pressure reading was perfectly normal", 3, 2, "pressure_to_blood"),
    ("He broke his collar bone playing football", 5, 4, "bone_to_collar"),
    ("The heart rate monitor beeped steadily", 3, 2, "rate_to_heart"),
    ("She scheduled a dental appointment for Tuesday", 5, 4, "appointment_to_dental"),
    ("The waiting room was full of patients", 3, 2, "room_to_waiting"),
]

# ── All new controls combined ───────────────────────────────────────

new_controls = (food_controls + nature_controls + home_controls + 
                travel_controls + tech_controls + health_controls)

# ── All control pairs (original + new) ──────────────────────────────

all_control_pairs = original_controls + new_controls


# ── Usage ───────────────────────────────────────────────────────────
#
# from expanded_control_pairs import all_control_pairs, new_controls
# from src.binding_template import *
#
# model = HookedTransformer.from_pretrained("gpt2-xl")
#
# # Verify token indices first!
# verify_tokens(model, [p[0] for p in all_control_pairs])
#
# # Then run
# scores, summary = run_binding_analysis(model, all_control_pairs)

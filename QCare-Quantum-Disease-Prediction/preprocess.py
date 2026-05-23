# preprocess.py — Feature encoding and normalization

REQUIRED_FIELDS = [
    "age",
    "chest_pain",
    "difficulty_breathing",
    "fever_cough",
    "sleep_hours",
    "stress_level",
    "physical_activity",
    "bmi",
    "smoking",
    "alcohol",
]

PHYSICAL_ACTIVITY_MAP = {
    "low": 0.0,
    "medium": 0.5,
    "high": 1.0,
}


def _encode_bool(value: object, field: str) -> float:
    """Accept True/False or 1/0 and return 1.0 or 0.0."""
    if value in (True, 1):
        return 1.0
    if value in (False, 0):
        return 0.0
    raise ValueError(
        f"Field '{field}' must be a boolean (True/False) or integer (1/0); got {value!r}."
    )


def preprocess(patient: dict) -> list[float]:
    """
    Encode and normalize patient inputs into a fixed-length feature vector.

    Args:
        patient: dict with keys:
            age (int)                       — valid range 1–120
            chest_pain (bool | int)         — True/False or 1/0
            difficulty_breathing (bool|int) — True/False or 1/0
            fever_cough (bool | int)        — True/False or 1/0
            sleep_hours (float)             — valid range 1–24
            stress_level (int)              — valid range 1–10
            physical_activity (str)         — 'low' | 'medium' | 'high'
            bmi (float)                     — valid range 10–60
            smoking (bool | int)            — True/False or 1/0
            alcohol (bool | int)            — True/False or 1/0

    Returns:
        Feature vector of length 10, all values in [0.0, 1.0].
        Index mapping:
            0: age, 1: chest_pain, 2: difficulty_breathing, 3: fever_cough,
            4: sleep_hours, 5: stress_level, 6: physical_activity,
            7: bmi, 8: smoking, 9: alcohol

    Raises:
        ValueError: if any required field is missing or out of its valid range.
    """
    # --- 1. Check for missing fields ---
    for field in REQUIRED_FIELDS:
        if field not in patient:
            raise ValueError(
                f"Missing required field: '{field}'. "
                f"Expected fields: {REQUIRED_FIELDS}."
            )

    # --- 2. Extract and validate each field ---

    # Index 0: age — min-max: (age - 1) / (120 - 1)
    age = patient["age"]
    if not (1 <= age <= 120):
        raise ValueError(
            f"Field 'age' must be in the range [1, 120]; got {age!r}."
        )
    age_norm = (age - 1) / (120 - 1)

    # Index 1: chest_pain — bool → 1.0 / 0.0
    chest_pain_norm = _encode_bool(patient["chest_pain"], "chest_pain")

    # Index 2: difficulty_breathing — bool → 1.0 / 0.0
    difficulty_breathing_norm = _encode_bool(
        patient["difficulty_breathing"], "difficulty_breathing"
    )

    # Index 3: fever_cough — bool → 1.0 / 0.0
    fever_cough_norm = _encode_bool(patient["fever_cough"], "fever_cough")

    # Index 4: sleep_hours — min-max: (hours - 1) / (24 - 1)
    sleep_hours = patient["sleep_hours"]
    if not (1 <= sleep_hours <= 24):
        raise ValueError(
            f"Field 'sleep_hours' must be in the range [1, 24]; got {sleep_hours!r}."
        )
    sleep_hours_norm = (sleep_hours - 1) / (24 - 1)

    # Index 5: stress_level — min-max: (level - 1) / (10 - 1)
    stress_level = patient["stress_level"]
    if not (1 <= stress_level <= 10):
        raise ValueError(
            f"Field 'stress_level' must be in the range [1, 10]; got {stress_level!r}."
        )
    stress_level_norm = (stress_level - 1) / (10 - 1)

    # Index 6: physical_activity — ordinal: low=0.0, medium=0.5, high=1.0
    physical_activity = patient["physical_activity"]
    if physical_activity not in PHYSICAL_ACTIVITY_MAP:
        raise ValueError(
            f"Field 'physical_activity' must be one of "
            f"{list(PHYSICAL_ACTIVITY_MAP.keys())}; got {physical_activity!r}."
        )
    physical_activity_norm = PHYSICAL_ACTIVITY_MAP[physical_activity]

    # Index 7: bmi — min-max: (bmi - 10) / (60 - 10)
    bmi = patient["bmi"]
    if not (10 <= bmi <= 60):
        raise ValueError(
            f"Field 'bmi' must be in the range [10, 60]; got {bmi!r}."
        )
    bmi_norm = (bmi - 10) / (60 - 10)

    # Index 8: smoking — bool → 1.0 / 0.0
    smoking_norm = _encode_bool(patient["smoking"], "smoking")

    # Index 9: alcohol — bool → 1.0 / 0.0
    alcohol_norm = _encode_bool(patient["alcohol"], "alcohol")

    # --- 3. Assemble and return the feature vector ---
    return [
        age_norm,                   # 0
        chest_pain_norm,            # 1
        difficulty_breathing_norm,  # 2
        fever_cough_norm,           # 3
        sleep_hours_norm,           # 4
        stress_level_norm,          # 5
        physical_activity_norm,     # 6
        bmi_norm,                   # 7
        smoking_norm,               # 8
        alcohol_norm,               # 9
    ]

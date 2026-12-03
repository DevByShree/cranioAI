from typing import Dict
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


MIN_SCORE = 0
MAX_SCORE = 100
STEP = 1

UNIVERSE = np.linspace(MIN_SCORE, MAX_SCORE, 101)


def create_score_antecedent(name: str) -> ctrl.Antecedent:

    score = ctrl.Antecedent(UNIVERSE, name)

    score["low"] = fuzz.trimf(
        score.universe,
        [0, 0, 55]
    )

    score["medium"] = fuzz.trimf(
        score.universe,
        [45, 70, 90]
    )

    score["high"] = fuzz.trimf(
        score.universe,
        [75, 100, 100]
    )

    return score


def create_input_variables() -> Dict[str, ctrl.Antecedent]:

    regions = [
        "overall",
        "eyes",
        "eyebrows",
        "nose",
        "mouth",
        "jaw",
    ]

    return {
        region: create_score_antecedent(region)
        for region in regions
    }


def create_priority_consequent() -> ctrl.Consequent:

    priority = ctrl.Consequent(UNIVERSE, "priority")

    priority["low"] = fuzz.trimf(
        priority.universe,
        [0, 0, 25]
    )

    priority["medium"] = fuzz.trimf(
        priority.universe,
        [20, 45, 70]
    )

    priority["high"] = fuzz.trimf(
        priority.universe,
        [60, 80, 95]
    )

    priority["very_high"] = fuzz.trimf(
    priority.universe,
    [85, 100, 100]
)

    return priority
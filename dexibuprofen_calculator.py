"""Dexibuprofen dosing calculator for syrup and tablet forms."""
import argparse
from dataclasses import dataclass
from typing import Optional, Tuple

PEDIATRIC_MIN_MG_PER_KG = 5
PEDIATRIC_MAX_MG_PER_KG = 10
PEDIATRIC_MAX_MG_PER_KG_DAY = 30
ADULT_DOSE_MG = 400
ADULT_MAX_DAILY_MG = 1200


def _validate_positive(name: str, value: Optional[float]) -> Optional[float]:
    if value is None:
        return None
    if value <= 0:
        raise ValueError(f"{name} must be greater than 0")
    return value


def pediatric_dose_range(weight_kg: float) -> Tuple[float, float, float]:
    """Return (min_mg_per_dose, max_mg_per_dose, max_mg_per_day)."""
    weight_kg = _validate_positive("weight_kg", weight_kg)
    if weight_kg is None:
        raise ValueError("weight_kg is required for pediatric dosing")

    min_mg = weight_kg * PEDIATRIC_MIN_MG_PER_KG
    max_mg = weight_kg * PEDIATRIC_MAX_MG_PER_KG
    max_day = weight_kg * PEDIATRIC_MAX_MG_PER_KG_DAY
    return min_mg, max_mg, max_day


def adult_dose() -> Tuple[float, float]:
    return ADULT_DOSE_MG, ADULT_MAX_DAILY_MG


@dataclass
class SyrupStrength:
    mg_per_5ml: float = 60.0

    @property
    def mg_per_ml(self) -> float:
        return self.mg_per_5ml / 5

    def ml_for_mg(self, mg: float) -> float:
        return mg / self.mg_per_ml


def syrup_volume_range(strength: SyrupStrength, mg_range: Tuple[float, float]) -> Tuple[float, float]:
    min_ml = strength.ml_for_mg(mg_range[0])
    max_ml = strength.ml_for_mg(mg_range[1])
    return min_ml, max_ml


def tablet_count_range(tablet_mg: float, mg_range: Tuple[float, float]) -> Tuple[float, float]:
    tablet_mg = _validate_positive("tablet_mg", tablet_mg)
    min_tablets = mg_range[0] / tablet_mg
    max_tablets = mg_range[1] / tablet_mg
    return min_tablets, max_tablets


def format_range(value_range: Tuple[float, float], unit: str) -> str:
    return f"{value_range[0]:.1f}–{value_range[1]:.1f} {unit}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Calculate dexibuprofen dosing guidance for syrup and tablets."
    )
    parser.add_argument("form", choices=["syrup", "tablet"], help="Dosage form")
    parser.add_argument(
        "--weight",
        type=float,
        help="Weight in kilograms (required for patients under 18 years)",
    )
    parser.add_argument(
        "--age",
        type=float,
        default=18,
        help="Age in years (defaults to 18)",
    )
    parser.add_argument(
        "--syrup-strength",
        type=float,
        default=60,
        help="Syrup strength in mg per 5 mL (default: 60)",
    )
    parser.add_argument(
        "--tablet-strength",
        type=float,
        default=200,
        help="Tablet strength in mg per tablet (default: 200)",
    )
    return parser


def calculate(form: str, age: float, weight: Optional[float], syrup_strength: float, tablet_strength: float) -> str:
    age = _validate_positive("age", age)
    weight = _validate_positive("weight", weight) if weight is not None else None

    if age < 18 and weight is None:
        raise ValueError("Weight is required for patients under 18 years old.")

    if age < 18:
        mg_range = pediatric_dose_range(weight)
        min_mg, max_mg, max_day = mg_range
        lines = [
            "Pediatric dosing (every 6–8 hours):",
            f"  Dose range: {min_mg:.0f}–{max_mg:.0f} mg per dose",
            f"  Max per 24h: {max_day:.0f} mg",
        ]
    else:
        dose, max_day = adult_dose()
        mg_range = (dose, dose)
        lines = [
            "Adult dosing:",
            f"  Typical dose: {dose:.0f} mg every 6–8 hours",
            f"  Max per 24h: {max_day:.0f} mg",
        ]

    if form == "syrup":
        strength = SyrupStrength(mg_per_5ml=syrup_strength)
        volume_range = syrup_volume_range(strength, (mg_range[0], mg_range[1]))
        lines.append(
            f"  Syrup volume: {format_range(volume_range, 'mL')} (at {strength.mg_per_5ml:.0f} mg/5 mL)"
        )
    else:
        tablet_range = tablet_count_range(tablet_strength, (mg_range[0], mg_range[1]))
        lines.append(
            f"  Tablets per dose: {format_range(tablet_range, 'tablets')} (at {tablet_strength:.0f} mg/tablet)"
        )

    lines.append("\n⚠️ Always verify dosing with a clinician and local guidelines.")
    return "\n".join(lines)


def main(argv=None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    result = calculate(
        form=args.form,
        age=args.age,
        weight=args.weight,
        syrup_strength=args.syrup_strength,
        tablet_strength=args.tablet_strength,
    )
    print(result)


if __name__ == "__main__":
    main()

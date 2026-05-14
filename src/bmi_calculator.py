"""
Dog BMI calculator with breed and age adjustments.
"""

# Breed adjustment factors by age group
BREED_FACTORS = {
    "labrador retriever": {"puppy": 0.90, "adult": 1.00, "senior": 1.10},
    "golden retriever": {"puppy": 0.90, "adult": 1.00, "senior": 1.10},
    "german shepherd": {"puppy": 0.90, "adult": 1.00, "senior": 1.10},
    "beagle": {"puppy": 0.90, "adult": 1.00, "senior": 1.10},
    "poodle": {"puppy": 0.95, "adult": 1.00, "senior": 1.05},
    "rottweiler": {"puppy": 0.90, "adult": 1.00, "senior": 1.10},
    "bulldog": {"puppy": 0.85, "adult": 0.95, "senior": 1.05},
    "boxer": {"puppy": 0.95, "adult": 1.00, "senior": 1.05},
    "dachshund": {"puppy": 0.80, "adult": 0.90, "senior": 1.00},
    "doberman pinscher": {"puppy": 0.95, "adult": 1.00, "senior": 1.05},
    "chihuahua": {"puppy": 0.80, "adult": 0.90, "senior": 1.00},
    "pomeranian": {"puppy": 0.80, "adult": 0.90, "senior": 1.00},
    "shih tzu": {"puppy": 0.85, "adult": 0.95, "senior": 1.05},
    "australian shepherd": {"puppy": 0.95, "adult": 1.00, "senior": 1.05},
    "siberian husky": {"puppy": 0.95, "adult": 1.00, "senior": 1.05},
    "mixed breed": {"puppy": 0.90, "adult": 1.00, "senior": 1.05},
    "unknown": {"puppy": 0.90, "adult": 1.00, "senior": 1.05},
}


def get_supported_breeds() -> list:
    """Return list of supported breed names."""
    return list(BREED_FACTORS.keys())


def get_breed_factor(breed: str, age_group: str) -> float:
    """
    Get the BMI adjustment factor for a breed and age group.
    
    Args:
        breed: Dog breed name (case insensitive)
        age_group: 'puppy', 'adult', or 'senior'
        
    Returns:
        Adjustment factor (float)
        
    Raises:
        ValueError: If breed or age_group not recognized
    """
    breed_lower = breed.lower().strip()
    age_lower = age_group.lower().strip()
    
    if breed_lower not in BREED_FACTORS:
        # Try partial match
        for known_breed in BREED_FACTORS:
            if breed_lower in known_breed or known_breed in breed_lower:
                breed_lower = known_breed
                break
        else:
            # Use default if no match
            print(f"⚠ Unknown breed '{breed}', using default factors")
            breed_lower = "unknown"
    
    if age_lower not in ['puppy', 'adult', 'senior']:
        raise ValueError(f"Invalid age_group: {age_group}. Must be 'puppy', 'adult', or 'senior'")
    
    return BREED_FACTORS[breed_lower][age_lower]


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculate base BMI.
    
    Args:
        weight_kg: Dog weight in kilograms
        height_m: Dog height in meters (shoulder height)
        
    Returns:
        BMI value
    """
    if height_m <= 0:
        raise ValueError("Height must be positive")
    if weight_kg <= 0:
        raise ValueError("Weight must be positive")
    return weight_kg / (height_m ** 2)


def classify_bmi(adjusted_bmi: float) -> tuple:
    """
    Classify BMI status.
    
    Args:
        adjusted_bmi: Breed and age adjusted BMI value
        
    Returns:
        Tuple of (status, recommendation)
    """
    if adjusted_bmi < 70:
        return "Underweight", "Consider increasing food portions or consult a vet."
    elif adjusted_bmi <= 90:
        return "Normal", "Great! Maintain current diet and exercise routine."
    else:
        return "Overweight", "Consider reducing portions and increasing exercise."


def get_age_group_from_years(age_years: float) -> str:
    """Convert numeric age to age group."""
    if age_years < 1:
        return "puppy"
    elif age_years < 7:
        return "adult"
    else:
        return "senior"


def calculate_dog_bmi(weight_kg: float, height_m: float, breed: str, 
                      age_group: str = None, age_years: float = None) -> dict:
    """
    Calculate complete BMI analysis for a dog.
    
    Args:
        weight_kg: Dog weight in kilograms
        height_m: Dog height in meters
        breed: Dog breed name
        age_group: 'puppy', 'adult', or 'senior' (optional if age_years provided)
        age_years: Age in years (optional if age_group provided)
        
    Returns:
        Dictionary with BMI analysis results
    """
    # Determine age group
    if age_group is None and age_years is not None:
        age_group = get_age_group_from_years(age_years)
    elif age_group is None:
        raise ValueError("Must provide either age_group or age_years")
    
    # Calculate BMI
    base_bmi = calculate_bmi(weight_kg, height_m)
    factor = get_breed_factor(breed, age_group)
    adjusted_bmi = base_bmi * factor
    status, recommendation = classify_bmi(adjusted_bmi)
    
    return {
        'breed': breed.title(),
        'age_group': age_group,
        'weight_kg': weight_kg,
        'height_m': height_m,
        'base_bmi': round(base_bmi, 2),
        'adjustment_factor': factor,
        'adjusted_bmi': round(adjusted_bmi, 2),
        'status': status,
        'recommendation': recommendation
    }


def print_bmi_report(result: dict):
    """Pretty print BMI analysis results."""
    print("\n" + "="*50)
    print("📊 DOG BMI ANALYSIS REPORT")
    print("="*50)
    print(f"\n🐕 {result['breed']} ({result['age_group'].title()})")
    print(f"   Weight: {result['weight_kg']} kg")
    print(f"   Height: {result['height_m']} m")
    print(f"\n📈 Base BMI: {result['base_bmi']}")
    print(f"   Adjustment factor: {result['adjustment_factor']}")
    print(f"   Adjusted BMI: {result['adjusted_bmi']}")
    print(f"\n✅ Status: {result['status']}")
    print(f"   💡 {result['recommendation']}")
    print("="*50 + "\n")

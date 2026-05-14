#!/usr/bin/env python
"""
Dog Age Prediction & BMI Analysis - Main Entry Point

This script provides a complete pipeline:
1. Predict dog age from image and/or audio (with audio heuristics)
2. Calculate breed-adjusted BMI based on predicted age group

Usage:
    python main.py --image data/images/dog.jpg --audio data/audio/bark.wav
    python main.py --image data/images/dog.jpg --breed "labrador retriever" --weight 25 --height 0.6
"""
import argparse
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from src.predictor import DogAgePredictor, print_prediction_report
from src.bmi_calculator import calculate_dog_bmi, print_bmi_report, get_supported_breeds


def main():
    parser = argparse.ArgumentParser(
        description="Dog Age Prediction & BMI Analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Predict age only
  python main.py --image data/images/download.jpg --audio data/audio/puppy.aiff
  
  # Predict age + calculate BMI
  python main.py --image data/images/download.jpg --breed "labrador" --weight 25 --height 0.6
  
  # List supported breeds
  python main.py --list-breeds
        """
    )
    
    # Input files
    parser.add_argument('--image', type=str, help='Path to dog image file')
    parser.add_argument('--audio', type=str, help='Path to dog audio/bark file')
    
    # BMI inputs (optional)
    parser.add_argument('--breed', type=str, help='Dog breed name')
    parser.add_argument('--weight', type=float, help='Dog weight in kg')
    parser.add_argument('--height', type=float, help='Dog height in meters (shoulder height)')
    
    # Options
    parser.add_argument('--no-heuristics', action='store_true',
                        help='Disable audio analysis heuristics')
    parser.add_argument('--model-dir', type=str, default='models',
                        help='Directory containing model files (default: models/)')
    parser.add_argument('--list-breeds', action='store_true',
                        help='List all supported breeds and exit')
    parser.add_argument('--interactive', '-i', action='store_true',
                        help='Interactive mode: prompt for BMI inputs after prediction')
    
    args = parser.parse_args()
    
    # List breeds and exit
    if args.list_breeds:
        print("\n📋 Supported breeds:")
        for breed in get_supported_breeds():
            print(f"   • {breed.title()}")
        print()
        return
    
    # Validate inputs
    if not args.image and not args.audio:
        print("❌ Error: Provide at least --image or --audio")
        parser.print_help()
        return
    
    # Resolve paths
    base_dir = Path(__file__).parent
    model_dir = base_dir / args.model_dir
    
    image_path = None
    audio_path = None
    
    if args.image:
        image_path = Path(args.image)
        if not image_path.is_absolute():
            image_path = base_dir / args.image
        if not image_path.exists():
            print(f"❌ Error: Image file not found: {image_path}")
            return
    
    if args.audio:
        audio_path = Path(args.audio)
        if not audio_path.is_absolute():
            audio_path = base_dir / args.audio
        if not audio_path.exists():
            print(f"❌ Error: Audio file not found: {audio_path}")
            return
    
    # Initialize predictor
    print(f"\n🔧 Loading models from {model_dir}...")
    predictor = DogAgePredictor(model_dir=str(model_dir))
    
    # Run prediction
    print(f"\n🔍 Running prediction...")
    results = predictor.predict_fusion(
        image_path=str(image_path) if image_path else None,
        audio_path=str(audio_path) if audio_path else None,
        apply_audio_heuristics=not args.no_heuristics
    )
    
    # Print prediction report
    age_group = print_prediction_report(results)
    
    # BMI calculation
    if age_group:
        breed = args.breed
        weight = args.weight
        height = args.height
        
        # Interactive mode - prompt for missing values
        if args.interactive:
            print("\n" + "="*50)
            print("📊 BMI CALCULATION")
            print("="*50)
            print(f"\n🎯 Using predicted age group: {age_group.upper()}")
            print("\nEnter the following details for BMI calculation:\n")
            
            if not breed:
                print("📋 Supported breeds:")
                breeds = get_supported_breeds()
                for i, b in enumerate(breeds[:10]):
                    print(f"   • {b.title()}")
                if len(breeds) > 10:
                    print(f"   ... and {len(breeds) - 10} more")
                breed = input("\n🐕 Enter dog breed: ").strip()
            
            if not weight:
                weight = float(input("⚖️  Enter weight (kg): ").strip())
            
            if not height:
                height = float(input("📏 Enter height (meters, e.g., 0.6): ").strip())
        
        # Calculate BMI if all inputs provided
        if breed and weight and height:
            bmi_result = calculate_dog_bmi(
                weight_kg=weight,
                height_m=height,
                breed=breed,
                age_group=age_group
            )
            print_bmi_report(bmi_result)
        elif args.breed or args.weight or args.height:
            print("\n⚠ BMI calculation requires --breed, --weight, and --height")
            print("   Or use --interactive mode to be prompted for values")
    
    print("✅ Done!\n")


if __name__ == "__main__":
    main()

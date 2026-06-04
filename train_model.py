"""
Model Training Script for YOLOv8
Author: Development Team
Description: Train custom YOLOv8 model on parking detection dataset
"""

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

import torch
from ultralytics import YOLO


def main():
    """Main training function"""
    
    parser = argparse.ArgumentParser(
        description='Train YOLOv8 model for parking detection'
    )
    parser.add_argument(
        '--data',
        type=str,
        default='dataset/',
        help='Path to dataset directory'
    )
    parser.add_argument(
        '--epochs',
        type=int,
        default=100,
        help='Number of training epochs'
    )
    parser.add_argument(
        '--batch-size',
        type=int,
        default=16,
        help='Batch size for training'
    )
    parser.add_argument(
        '--img-size',
        type=int,
        default=640,
        help='Input image size'
    )
    parser.add_argument(
        '--device',
        type=int,
        default=0,
        help='Device to train on (0 for GPU, -1 for CPU)'
    )
    parser.add_argument(
        '--model',
        type=str,
        default='yolov8s',
        choices=['yolov8n', 'yolov8s', 'yolov8m', 'yolov8l', 'yolov8x'],
        help='YOLOv8 model size'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='models/trained_model/',
        help='Output directory for trained model'
    )
    
    args = parser.parse_args()
    
    print(f"[{datetime.now()}] Starting Model Training...")
    print("-" * 60)
    print(f"Dataset: {args.data}")
    print(f"Epochs: {args.epochs}")
    print(f"Batch Size: {args.batch_size}")
    print(f"Image Size: {args.img_size}")
    print(f"Model: {args.model}")
    print(f"Device: {'GPU' if args.device >= 0 else 'CPU'}")
    print("-" * 60)
    
    # Check CUDA availability
    if args.device >= 0:
        if not torch.cuda.is_available():
            print("Warning: CUDA not available, falling back to CPU")
            args.device = -1
        else:
            print(f"CUDA Available: {torch.cuda.get_device_name(args.device)}")
    
    # Create output directory
    os.makedirs(args.output_dir, exist_ok=True)
    
    try:
        # Load pretrained model
        print(f"\nLoading {args.model} model...")
        model = YOLO(f'{args.model}.pt')
        
        # Prepare data
        print("Preparing dataset...")
        data_yaml = os.path.join(args.data, 'data.yaml')
        
        if not os.path.exists(data_yaml):
            print(f"Warning: {data_yaml} not found")
            print("Please ensure dataset is properly structured with data.yaml")
            return 1
        
        # Train model
        print("\nStarting training...")
        results = model.train(
            data=data_yaml,
            epochs=args.epochs,
            imgsz=args.img_size,
            batch=args.batch_size,
            device=args.device,
            project=args.output_dir,
            name=f'parking_detection_{datetime.now().strftime("%Y%m%d_%H%M%S")}',
            patience=20,
            save=True,
            verbose=True,
            plots=True
        )
        
        # Save model
        model_path = os.path.join(args.output_dir, 'best_model.pt')
        model.save(model_path)
        
        print("\n" + "=" * 60)
        print("TRAINING COMPLETE")
        print("=" * 60)
        print(f"Model saved to: {model_path}")
        print(f"Training results: {results}")
        
        # Validation
        print("\nRunning validation...")
        val_results = model.val()
        print(f"Validation results: {val_results}")
        
        return 0
    
    except Exception as e:
        print(f"Error during training: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())

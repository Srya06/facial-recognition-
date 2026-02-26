#!/usr/bin/env python3
"""
Dataset Collection Script
Captures 10-20 images per person via webcam
"""

import cv2
import os
import time
import numpy as np
from pathlib import Path

class DatasetCollector:
    def __init__(self, dataset_path="backend/dataset"):
        self.dataset_path = Path(dataset_path)
        self.dataset_path.mkdir(exist_ok=True)
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
    def collect_person_images(self, person_name, num_images=20):
        """Capture images for a specific person"""
        
        # Create person folder
        person_folder = self.dataset_path / person_name
        person_folder.mkdir(exist_ok=True)
        
        # Count existing images
        existing = len(list(person_folder.glob("*.jpg")))
        if existing >= num_images:
            print(f"✅ {person_name} already has {existing} images. Skipping...")
            return
        
        # Initialize webcam
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("❌ Error: Could not open webcam")
            return
        
        print(f"\n📸 Collecting images for: {person_name}")
        print("Instructions:")
        print("- Look at the camera")
        print("- Change angles and expressions")
        print("- Press SPACE to capture, 'q' to quit")
        print(f"Need {num_images - existing} more images\n")
        
        count = existing
        time.sleep(2)
        
        while count < num_images:
            # Read frame
            ret, frame = cap.read()
            if not ret:
                print("❌ Failed to grab frame")
                break
            
            # Detect face for preview
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(
                gray, 1.1, 5, minSize=(100, 100)
            )
            
            # Draw rectangle around face
            display_frame = frame.copy()
            for (x, y, w, h) in faces:
                cv2.rectangle(display_frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # Add text overlay
            cv2.putText(display_frame, f"Images: {count}/{num_images}", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(display_frame, "SPACE: Capture | q: Quit", 
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Show frame
            cv2.imshow('Dataset Collection', display_frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord(' '):  # Space key
                # Save image if face detected
                if len(faces) > 0:
                    # Use largest face
                    largest_face = max(faces, key=lambda f: f[2] * f[3])
                    x, y, w, h = largest_face
                    
                    # Add margin
                    margin = 20
                    x = max(0, x - margin)
                    y = max(0, y - margin)
                    w = min(frame.shape[1] - x, w + 2*margin)
                    h = min(frame.shape[0] - y, h + 2*margin)
                    
                    # Crop and save face region
                    face_roi = frame[y:y+h, x:x+w]
                    
                    # Generate filename with timestamp
                    timestamp = int(time.time() * 1000)
                    filename = person_folder / f"{person_name}_{timestamp}.jpg"
                    cv2.imwrite(str(filename), face_roi)
                    
                    count += 1
                    print(f"✅ Captured {count}/{num_images}")
                else:
                    print("❌ No face detected - not saving")
                    
            elif key == ord('q'):
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        
        print(f"\n✅ Collection complete for {person_name}: {count} images")
    
    def validate_dataset(self):
        """Validate dataset quality"""
        print("\n🔍 Validating dataset...")
        
        results = {}
        for person_folder in self.dataset_path.iterdir():
            if person_folder.is_dir():
                images = list(person_folder.glob("*.jpg"))
                
                # Check count
                count_valid = len(images) >= 10
                
                # Check face presence in each image
                face_present = 0
                for img_path in images[:5]:  # Check first 5 images
                    img = cv2.imread(str(img_path))
                    if img is not None:
                        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                        faces = self.face_cascade.detectMultiScale(gray, 1.1, 5)
                        if len(faces) > 0:
                            face_present += 1
                
                face_ratio = face_present / min(5, len(images))
                face_valid = face_ratio > 0.8
                
                results[person_folder.name] = {
                    "total_images": len(images),
                    "count_valid": count_valid,
                    "face_detection_rate": f"{face_ratio*100:.1f}%",
                    "face_valid": face_valid,
                    "status": "✅ PASS" if (count_valid and face_valid) else "❌ FAIL"
                }
        
        # Print results
        print("\n" + "="*60)
        print("DATASET VALIDATION RESULTS")
        print("="*60)
        for person, stats in results.items():
            print(f"\n{person}:")
            for key, value in stats.items():
                print(f"  {key}: {value}")
        
        return results

def main():
    collector = DatasetCollector()
    
    while True:
        print("\n" + "="*50)
        print("DATASET COLLECTION MENU")
        print("="*50)
        print("1. Add new team member")
        print("2. Validate dataset")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == '1':
            name = input("Enter member name: ").strip()
            if name:
                num = input("Number of images to capture (default 20): ").strip()
                num = int(num) if num.isdigit() else 20
                collector.collect_person_images(name, num)
        elif choice == '2':
            collector.validate_dataset()
        elif choice == '3':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
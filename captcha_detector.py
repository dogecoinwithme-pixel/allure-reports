#!/usr/bin/env python3
"""
🤖 CAPTCHA DETECTION & ANALYSIS UTILITY
Advanced CAPTCHA detection with image analysis and evidence collection
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import json
import os
from datetime import datetime
import base64
import io
import re

class CAPTCHADetector:
    def __init__(self):
        self.evidence_dir = "failure_artifacts/captcha_analysis"
        os.makedirs(self.evidence_dir, exist_ok=True)
        
        # Common CAPTCHA patterns and indicators
        self.text_indicators = [
            'captcha', 'recaptcha', 'hcaptcha', 'h-captcha',
            'i\'m not a robot', 'verify you are human',
            'complete the captcha', 'security check',
            'prove you are not a robot', 'human verification',
            'cloudflare security check', 'please verify',
            'robot verification', 'anti-robot verification'
        ]
        
        self.dom_selectors = [
            'div[id*="captcha"]', 'div[class*="captcha"]',
            'div[id*="recaptcha"]', 'div[class*="recaptcha"]',
            'iframe[src*="captcha"]', 'iframe[src*="recaptcha"]',
            'img[src*="captcha"]', 'img[alt*="captcha"]',
            '.g-recaptcha', '.h-captcha', '.cf-turnstile'
        ]
        
        self.url_patterns = [
            'captcha', 'verify', 'challenge', 'security-check',
            'robot-check', 'human-verification', 'anti-bot'
        ]
    
    def analyze_screenshot(self, screenshot_path):
        """Analyze screenshot for CAPTCHA elements using image processing"""
        analysis_results = {
            'captcha_detected': False,
            'confidence_score': 0.0,
            'detection_methods': [],
            'evidence': {}
        }
        
        try:
            # Load image
            image = cv2.imread(screenshot_path)
            if image is None:
                return analysis_results
            
            # Convert to different color spaces for analysis
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
            
            # 1. Check for checkbox patterns (reCAPTCHA checkbox)
            checkbox_detected = self.detect_checkbox_pattern(gray)
            if checkbox_detected:
                analysis_results['detection_methods'].append('checkbox_pattern')
                analysis_results['confidence_score'] += 0.3
            
            # 2. Check for grid patterns (image selection CAPTCHAs)
            grid_detected = self.detect_grid_pattern(gray)
            if grid_detected:
                analysis_results['detection_methods'].append('grid_pattern')
                analysis_results['confidence_score'] += 0.4
            
            # 3. Check for distorted text patterns
            text_pattern_detected = self.detect_distorted_text(gray)
            if text_pattern_detected:
                analysis_results['detection_methods'].append('distorted_text')
                analysis_results['confidence_score'] += 0.5
            
            # 4. Check for loading spinners (CloudFlare challenges)
            spinner_detected = self.detect_loading_spinner(image)
            if spinner_detected:
                analysis_results['detection_methods'].append('loading_spinner')
                analysis_results['confidence_score'] += 0.3
            
            # 5. Color-based detection (specific CAPTCHA color schemes)
            color_signature = self.detect_captcha_colors(hsv)
            if color_signature:
                analysis_results['detection_methods'].append('color_signature')
                analysis_results['confidence_score'] += 0.2
            
            # Set detection flag based on confidence
            if analysis_results['confidence_score'] >= 0.3:
                analysis_results['captcha_detected'] = True
            
            # Save analysis evidence
            analysis_results['evidence'] = self.save_analysis_evidence(
                screenshot_path, 
                analysis_results,
                image,
                gray
            )
            
        except Exception as e:
            analysis_results['error'] = str(e)
        
        return analysis_results
    
    def detect_checkbox_pattern(self, gray_image):
        """Detect reCAPTCHA-style checkbox patterns"""
        try:
            # Template matching for checkbox patterns
            # Look for square/rectangular shapes that could be checkboxes
            edges = cv2.Canny(gray_image, 50, 150)
            contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            checkbox_candidates = 0
            for contour in contours:
                area = cv2.contourArea(contour)
                if 100 < area < 5000:  # Reasonable checkbox size
                    # Check if contour is roughly square/rectangular
                    approx = cv2.approxPolyDP(contour, 0.02 * cv2.arcLength(contour, True), True)
                    if len(approx) == 4:  # Rectangle
                        checkbox_candidates += 1
            
            return checkbox_candidates >= 1
            
        except Exception:
            return False
    
    def detect_grid_pattern(self, gray_image):
        """Detect grid patterns typical of image selection CAPTCHAs"""
        try:
            # Detect horizontal and vertical lines
            horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1))
            vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 25))
            
            horizontal_lines = cv2.morphologyEx(gray_image, cv2.MORPH_OPEN, horizontal_kernel)
            vertical_lines = cv2.morphologyEx(gray_image, cv2.MORPH_OPEN, vertical_kernel)
            
            # Combine horizontal and vertical lines
            grid_mask = cv2.addWeighted(horizontal_lines, 0.5, vertical_lines, 0.5, 0.0)
            
            # Count grid intersections
            contours, _ = cv2.findContours(grid_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            # Look for grid-like arrangement
            if len(contours) >= 9:  # 3x3 grid minimum
                return True
            
            return False
            
        except Exception:
            return False
    
    def detect_distorted_text(self, gray_image):
        """Detect distorted text patterns typical of text CAPTCHAs"""
        try:
            # Apply various filters to enhance text detection
            # 1. Gaussian blur to smooth noise
            blurred = cv2.GaussianBlur(gray_image, (5, 5), 0)
            
            # 2. Adaptive thresholding
            thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
            
            # 3. Morphological operations to connect text components
            kernel = np.ones((3, 3), np.uint8)
            morph = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
            
            # 4. Find contours that could be text
            contours, _ = cv2.findContours(morph, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            text_like_contours = 0
            for contour in contours:
                area = cv2.contourArea(contour)
                if 50 < area < 2000:  # Text-like size
                    # Check aspect ratio
                    x, y, w, h = cv2.boundingRect(contour)
                    aspect_ratio = w / h if h > 0 else 0
                    if 0.1 < aspect_ratio < 5:  # Text-like aspect ratio
                        text_like_contours += 1
            
            return text_like_contours >= 3  # Multiple text-like elements
            
        except Exception:
            return False
    
    def detect_loading_spinner(self, image):
        """Detect loading spinners (CloudFlare-style challenges)"""
        try:
            # Convert to HSV for better color detection
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
            
            # Look for circular patterns
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            circles = cv2.HoughCircles(
                gray,
                cv2.HOUGH_GRADIENT,
                dp=1,
                minDist=30,
                param1=50,
                param2=30,
                minRadius=10,
                maxRadius=100
            )
            
            if circles is not None:
                circles = np.round(circles[0, :]).astype("int")
                # Check if we found circular patterns that could be spinners
                return len(circles) >= 1
            
            return False
            
        except Exception:
            return False
    
    def detect_captcha_colors(self, hsv_image):
        """Detect color signatures typical of CAPTCHA systems"""
        try:
            # reCAPTCHA typically uses specific color ranges
            # Blue range for reCAPTCHA
            blue_lower = np.array([100, 50, 50])
            blue_upper = np.array([130, 255, 255])
            blue_mask = cv2.inRange(hsv_image, blue_lower, blue_upper)
            
            # Gray/white range for checkboxes
            gray_lower = np.array([0, 0, 200])
            gray_upper = np.array([180, 30, 255])
            gray_mask = cv2.inRange(hsv_image, gray_lower, gray_upper)
            
            # Count pixels in CAPTCHA color ranges
            blue_pixels = cv2.countNonZero(blue_mask)
            gray_pixels = cv2.countNonZero(gray_mask)
            
            total_pixels = hsv_image.shape[0] * hsv_image.shape[1]
            
            # If significant portion is in CAPTCHA colors
            if (blue_pixels + gray_pixels) / total_pixels > 0.05:
                return True
            
            return False
            
        except Exception:
            return False
    
    def save_analysis_evidence(self, screenshot_path, analysis_results, original_image, gray_image):
        """Save detailed analysis evidence"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            base_name = f"captcha_analysis_{timestamp}"
            
            evidence = {}
            
            # Save annotated image showing detection areas
            annotated_image = original_image.copy()
            
            # Add detection annotations
            if 'checkbox_pattern' in analysis_results['detection_methods']:
                cv2.putText(annotated_image, "CHECKBOX DETECTED", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            if 'grid_pattern' in analysis_results['detection_methods']:
                cv2.putText(annotated_image, "GRID PATTERN DETECTED", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            if 'distorted_text' in analysis_results['detection_methods']:
                cv2.putText(annotated_image, "DISTORTED TEXT DETECTED", (10, 110), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # Save annotated image
            annotated_path = f"{self.evidence_dir}/{base_name}_annotated.png"
            cv2.imwrite(annotated_path, annotated_image)
            evidence['annotated_image'] = annotated_path
            
            # Save processed images
            gray_path = f"{self.evidence_dir}/{base_name}_grayscale.png"
            cv2.imwrite(gray_path, gray_image)
            evidence['grayscale_image'] = gray_path
            
            # Save analysis report
            report_path = f"{self.evidence_dir}/{base_name}_report.json"
            report_data = {
                'original_screenshot': screenshot_path,
                'analysis_timestamp': timestamp,
                'captcha_detected': analysis_results['captcha_detected'],
                'confidence_score': analysis_results['confidence_score'],
                'detection_methods': analysis_results['detection_methods'],
                'evidence_files': evidence
            }
            
            with open(report_path, 'w') as f:
                json.dump(report_data, f, indent=2)
            
            evidence['analysis_report'] = report_path
            
            return evidence
            
        except Exception as e:
            return {'error': str(e)}
    
    def analyze_page_source(self, page_source, url=None):
        """Analyze page source for CAPTCHA indicators"""
        analysis = {
            'text_indicators_found': [],
            'dom_elements_found': [],
            'url_indicators': [],
            'javascript_patterns': [],
            'captcha_score': 0
        }
        
        page_lower = page_source.lower()
        
        # Check text indicators
        for indicator in self.text_indicators:
            if indicator in page_lower:
                analysis['text_indicators_found'].append(indicator)
                analysis['captcha_score'] += 1
        
        # Check DOM elements (simplified - in real browser this would use actual DOM parsing)
        for selector in self.dom_selectors:
            # Convert CSS selector to simple text search
            search_terms = re.findall(r'[a-zA-Z-]+', selector)
            for term in search_terms:
                if term in page_lower and term not in ['div', 'class', 'src', 'alt', 'iframe', 'img']:
                    analysis['dom_elements_found'].append(term)
                    analysis['captcha_score'] += 0.5
        
        # Check URL patterns
        if url:
            url_lower = url.lower()
            for pattern in self.url_patterns:
                if pattern in url_lower:
                    analysis['url_indicators'].append(pattern)
                    analysis['captcha_score'] += 2
        
        # Check for JavaScript CAPTCHA patterns
        js_patterns = [
            'recaptcha', 'hcaptcha', 'turnstile', 'captcha',
            'grecaptcha.render', 'hcaptcha.render',
            'challenge-form', 'verification-challenge'
        ]
        
        for pattern in js_patterns:
            if pattern in page_lower:
                analysis['javascript_patterns'].append(pattern)
                analysis['captcha_score'] += 1
        
        return analysis
    
    def comprehensive_captcha_detection(self, screenshot_path=None, page_source=None, url=None):
        """Perform comprehensive CAPTCHA detection using all available methods"""
        results = {
            'overall_captcha_detected': False,
            'confidence_level': 'LOW',
            'detection_summary': {},
            'evidence_paths': []
        }
        
        total_score = 0
        detection_methods = []
        
        # Image analysis
        if screenshot_path and os.path.exists(screenshot_path):
            image_analysis = self.analyze_screenshot(screenshot_path)
            results['detection_summary']['image_analysis'] = image_analysis
            
            if image_analysis['captcha_detected']:
                total_score += image_analysis['confidence_score'] * 10
                detection_methods.append('image_analysis')
                
                if 'evidence' in image_analysis:
                    results['evidence_paths'].extend(image_analysis['evidence'].values())
        
        # Page source analysis
        if page_source:
            source_analysis = self.analyze_page_source(page_source, url)
            results['detection_summary']['source_analysis'] = source_analysis
            
            if source_analysis['captcha_score'] > 2:
                total_score += source_analysis['captcha_score']
                detection_methods.append('source_analysis')
        
        # Determine overall result
        if total_score >= 5:
            results['overall_captcha_detected'] = True
            if total_score >= 15:
                results['confidence_level'] = 'HIGH'
            elif total_score >= 10:
                results['confidence_level'] = 'MEDIUM'
            else:
                results['confidence_level'] = 'LOW'
        
        results['total_score'] = total_score
        results['detection_methods_used'] = detection_methods
        
        # Save comprehensive report
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_path = f"{self.evidence_dir}/comprehensive_captcha_report_{timestamp}.json"
        
        with open(report_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        results['comprehensive_report'] = report_path
        
        return results

if __name__ == "__main__":
    import sys
    
    detector = CAPTCHADetector()
    
    if len(sys.argv) > 1:
        screenshot_path = sys.argv[1]
        
        print(f"🔍 Analyzing screenshot: {screenshot_path}")
        results = detector.comprehensive_captcha_detection(screenshot_path=screenshot_path)
        
        print("\n📊 CAPTCHA DETECTION RESULTS")
        print("=" * 50)
        print(f"CAPTCHA Detected: {'YES' if results['overall_captcha_detected'] else 'NO'}")
        print(f"Confidence Level: {results['confidence_level']}")
        print(f"Total Score: {results['total_score']}")
        print(f"Detection Methods: {', '.join(results['detection_methods_used'])}")
        
        if results['evidence_paths']:
            print(f"\n📁 Evidence Files Generated:")
            for path in results['evidence_paths']:
                if isinstance(path, str):
                    print(f"  • {path}")
        
    else:
        print("Usage: python captcha_detector.py <screenshot_path>")
        print("Example: python captcha_detector.py failure_artifacts/screenshots/test_screenshot.png")

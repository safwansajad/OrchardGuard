"""
Test script for OrchardGuard Backend API
Run this after starting the server to verify all endpoints
"""

import requests
import json
from pathlib import Path

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health check endpoint"""
    print("\n1. Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    return response.status_code == 200

def test_root():
    """Test root endpoint"""
    print("\n2. Testing root endpoint...")
    response = requests.get(f"{BASE_URL}/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    return response.status_code == 200

def test_disease_list():
    """Test disease list endpoint"""
    print("\n3. Testing disease list...")
    response = requests.get(f"{BASE_URL}/api/disease/diseases")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
    return response.status_code == 200

def test_risk_assessment():
    """Test risk assessment endpoint"""
    print("\n4. Testing risk assessment...")
    payload = {
        "latitude": 34.08,
        "longitude": 74.79,
        "crop_stage": "growing"
    }
    response = requests.post(
        f"{BASE_URL}/api/risk/assess",
        json=payload
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_advice_generation():
    """Test advice generation endpoint"""
    print("\n5. Testing advice generation...")
    payload = {
        "disease_name": "Apple Scab",
        "disease_confidence": 0.87,
        "frost_risk": "HIGH",
        "disease_risk": "MEDIUM",
        "humidity_risk": "LOW",
        "temperature": 15.0,
        "humidity": 75.0,
        "crop_stage": "growing"
    }
    response = requests.post(
        f"{BASE_URL}/api/advice/generate",
        json=payload
    )
    print(f"   Status: {response.status_code}")
    print(f"   Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def main():
    """Run all tests"""
    print("=" * 60)
    print("OrchardGuard Backend API - Test Suite")
    print("=" * 60)
    
    tests = [
        test_health,
        test_root,
        test_disease_list,
        test_risk_assessment,
        test_advice_generation
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"   ERROR: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print(f"Tests Passed: {sum(results)}/{len(results)}")
    print("=" * 60)
    
    if all(results):
        print("✓ All tests passed!")
    else:
        print("✗ Some tests failed. Check the output above.")

if __name__ == "__main__":
    main()

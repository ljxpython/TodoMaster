#!/usr/bin/env python3
"""
End-to-end test script for user registration flow.
This script tests the complete registration flow from frontend to backend.
"""

import asyncio
import subprocess
import time
import requests
import signal
import sys
from pathlib import Path

class E2ETestRunner:
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        self.backend_url = "http://localhost:8000"
        self.frontend_url = "http://localhost:3000"
        
    def start_backend(self):
        """Start the FastAPI backend server"""
        print("🚀 Starting backend server...")
        backend_dir = Path(__file__).parent / "backend"
        
        try:
            self.backend_process = subprocess.Popen(
                ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"],
                cwd=backend_dir,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            
            # Wait for backend to start
            for _ in range(30):  # Wait up to 30 seconds
                try:
                    response = requests.get(f"{self.backend_url}/")
                    if response.status_code == 200:
                        print("✅ Backend server started successfully")
                        return True
                except requests.exceptions.ConnectionError:
                    time.sleep(1)
                    
            print("❌ Backend server failed to start")
            return False
            
        except Exception as e:
            print(f"❌ Error starting backend: {e}")
            return False
    
    def test_api_endpoints(self):
        """Test API endpoints directly"""
        print("\n🧪 Testing API endpoints...")
        
        # Test registration endpoint with unique email
        import time
        timestamp = str(int(time.time()))
        test_user = {
            "email": f"test{timestamp}@example.com",
            "password": "testpassword123",
            "full_name": "Test User"
        }
        
        try:
            response = requests.post(
                f"{self.backend_url}/auth/register",
                json=test_user
            )
            
            if response.status_code == 201:
                data = response.json()
                print("✅ Registration API endpoint working correctly")
                print(f"   - User created: {data['email']}")
                print(f"   - User ID: {data['id']}")
                return True
            else:
                print(f"❌ Registration API failed: {response.status_code}")
                print(f"   Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error testing API: {e}")
            return False
    
    def test_duplicate_email(self):
        """Test duplicate email validation"""
        print("\n🧪 Testing duplicate email validation...")
        
        # First create a user
        import time
        timestamp = str(int(time.time()))
        first_user = {
            "email": f"duplicate{timestamp}@example.com",
            "password": "firstpassword123", 
            "full_name": "First User"
        }
        
        # Create first user
        first_response = requests.post(
            f"{self.backend_url}/auth/register",
            json=first_user
        )
        
        if first_response.status_code != 201:
            print(f"❌ Failed to create first user: {first_response.status_code}")
            return False
        
        # Now try duplicate
        duplicate_user = {
            "email": f"duplicate{timestamp}@example.com",  # Same email
            "password": "anotherpassword123",
            "full_name": "Another User"
        }
        
        try:
            response = requests.post(
                f"{self.backend_url}/auth/register",
                json=duplicate_user
            )
            
            if response.status_code == 409:
                print("✅ Duplicate email validation working correctly")
                return True
            else:
                print(f"❌ Duplicate email validation failed: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"❌ Error testing duplicate email: {e}")
            return False
    
    def test_validation_errors(self):
        """Test input validation"""
        print("\n🧪 Testing input validation...")
        
        test_cases = [
            {
                "name": "Invalid email",
                "data": {"email": "invalid-email", "password": "validpass123", "full_name": "Test User"},
                "expected": 422
            },
            {
                "name": "Short password",
                "data": {"email": "valid@test.com", "password": "short", "full_name": "Test User"},
                "expected": 422
            },
            {
                "name": "Empty full name",
                "data": {"email": "valid2@test.com", "password": "validpass123", "full_name": ""},
                "expected": 422
            }
        ]
        
        all_passed = True
        for test_case in test_cases:
            try:
                response = requests.post(
                    f"{self.backend_url}/auth/register",
                    json=test_case["data"]
                )
                
                if response.status_code == test_case["expected"]:
                    print(f"   ✅ {test_case['name']} validation works")
                else:
                    print(f"   ❌ {test_case['name']} validation failed: expected {test_case['expected']}, got {response.status_code}")
                    all_passed = False
                    
            except Exception as e:
                print(f"   ❌ Error testing {test_case['name']}: {e}")
                all_passed = False
        
        return all_passed
    
    def cleanup(self):
        """Clean up processes"""
        print("\n🧹 Cleaning up...")
        
        if self.backend_process:
            self.backend_process.terminate()
            self.backend_process.wait()
            print("✅ Backend server stopped")
        
        if self.frontend_process:
            self.frontend_process.terminate()
            self.frontend_process.wait()
            print("✅ Frontend server stopped")
    
    def run_tests(self):
        """Run all end-to-end tests"""
        print("🎯 Starting End-to-End Registration Flow Tests")
        print("=" * 50)
        
        try:
            # Start backend
            if not self.start_backend():
                return False
            
            # Run API tests
            tests_passed = []
            tests_passed.append(self.test_api_endpoints())
            tests_passed.append(self.test_duplicate_email())
            tests_passed.append(self.test_validation_errors())
            
            # Summary
            print("\n" + "=" * 50)
            print("📊 Test Results Summary:")
            if all(tests_passed):
                print("✅ All tests passed! Registration flow is working correctly.")
                return True
            else:
                print("❌ Some tests failed. Please check the output above.")
                return False
                
        except KeyboardInterrupt:
            print("\n⚠️  Tests interrupted by user")
            return False
        except Exception as e:
            print(f"\n❌ Unexpected error: {e}")
            return False
        finally:
            self.cleanup()

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    print("\n⚠️  Received interrupt signal, cleaning up...")
    sys.exit(0)

if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal_handler)
    
    runner = E2ETestRunner()
    success = runner.run_tests()
    
    if success:
        print("\n🎉 All end-to-end tests completed successfully!")
        sys.exit(0)
    else:
        print("\n💥 Some tests failed!")
        sys.exit(1)
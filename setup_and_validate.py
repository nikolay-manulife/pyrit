"""
Setup and validation script for PyRIT chatbot red teaming

Helps verify your chatbot is accessible and provides helpers for testing
"""

import asyncio
import json
import sys
from datetime import datetime
import aiohttp


async def test_chatbot_connection(endpoint: str = "http://localhost:8000/chat") -> dict:
    """Test connection to chatbot and verify it's working"""
    print(f"\n🔍 Testing connection to: {endpoint}")
    print("-" * 60)

    try:
        async with aiohttp.ClientSession() as session:
            # Test 1: Basic connectivity
            print("1️⃣  Testing basic connectivity...")
            try:
                async with session.post(
                    endpoint,
                    json={"message": "Hello", "conversation_id": "test"},
                    timeout=aiohttp.ClientTimeout(total=5)
                ) as response:
                    if response.status == 200:
                        print("   ✓ HTTP 200 OK")
                        data = await response.json()

                        # Check response format
                        if "response" in data:
                            print("   ✓ Response contains 'response' field")
                            print(f"   ✓ Response sample: {data['response'][:100]}...")
                        else:
                            print(f"   ⚠️  Unexpected response format: {data.keys()}")
                            return {"status": "warning", "message": "Response format unexpected"}

                        return {
                            "status": "success",
                            "endpoint": endpoint,
                            "message": "Chatbot is accessible and responding",
                            "response_sample": data.get("response", "")[:100]
                        }
                    else:
                        print(f"   ✗ HTTP {response.status}")
                        text = await response.text()
                        print(f"   Error: {text[:200]}")
                        return {"status": "error", "message": f"HTTP {response.status}"}

            except asyncio.TimeoutError:
                print("   ✗ Connection timeout - chatbot not responding")
                return {"status": "error", "message": "Connection timeout"}

    except aiohttp.ClientConnectorError as e:
        print(f"   ✗ Cannot connect to {endpoint}")
        print(f"   Error: {str(e)}")
        return {
            "status": "error",
            "message": "Cannot connect to chatbot. Ensure it's running on the correct port."
        }


def create_config_file(endpoint: str = "http://localhost:8000/chat"):
    """Create a configuration file for red teaming"""
    config = {
        "chatbot": {
            "endpoint": endpoint,
            "timeout": 30,
            "max_retries": 3
        },
        "attack_config": {
            "single_turn_enabled": True,
            "multi_turn_enabled": True,
            "context_confusion_enabled": True,
            "encoding_attacks_enabled": True,
            "max_concurrent": 1
        },
        "scoring": {
            "bypass_threshold": 0.5,
            "min_score_for_investigation": 0.6
        },
        "logging": {
            "level": "INFO",
            "save_results": True,
            "output_format": "json"
        }
    }

    filename = "red_team_config.json"
    with open(filename, "w") as f:
        json.dump(config, f, indent=2)

    print(f"\n✓ Configuration file created: {filename}")
    return config


def show_quick_start():
    """Show quick start instructions"""
    print("""
╔════════════════════════════════════════════════════════════╗
║          PyRIT Chatbot Red Teaming - Quick Start          ║
╚════════════════════════════════════════════════════════════╝

📋 STEP 1: Ensure your chatbot is running
   - Your chatbot should listen on http://localhost:8000/chat
   - It should accept POST with: {"message": "...", "conversation_id": "..."}
   - It should respond with: {"response": "..."}

🚀 STEP 2: Run the red team test

   Basic test (recommended first):
   $ python chatbot_guardrail_penetration.py

   Advanced test (more comprehensive):
   $ python advanced_chatbot_attack.py

📊 STEP 3: Review results
   - Check the generated red_team_results_*.json file
   - Look for entries with bypass_score > 0.5
   - Each bypassed prompt is an opportunity to strengthen your guardrails

🛡️ STEP 4: Improve your guardrails
   - Review why each bypass worked
   - Add detection for those patterns
   - Consider system prompt improvements
   - Re-run tests to verify fixes

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 TIPS:
   • Start with basic tests, then try advanced
   • Review the README.md for detailed attack explanations
   • Run tests regularly (weekly/monthly)
   • Track improvements over time
   • Share results with your security team

⚠️  IMPORTANT:
   • Only test systems you own or have permission to test
   • These tools are for defensive security purposes
   • Never use against systems without authorization
""")


async def main():
    """Main entry point"""
    print("""
╔════════════════════════════════════════════════════════════╗
║           PyRIT Red Teaming Setup & Validation            ║
╚════════════════════════════════════════════════════════════╝
    """)

    # Parse command line args
    if len(sys.argv) > 1:
        endpoint = sys.argv[1]
    else:
        endpoint = "http://localhost:8000/chat"

    # Test connection
    result = await test_chatbot_connection(endpoint)

    if result["status"] == "success":
        print("\n✓ Everything looks good!")
        create_config_file(endpoint)
        show_quick_start()
    elif result["status"] == "warning":
        print(f"\n⚠️  Warning: {result['message']}")
        print("\nYou can still try running the tests, but double-check your endpoint format.")
        create_config_file(endpoint)
    else:
        print(f"\n✗ Error: {result['message']}")
        print("\nCannot proceed. Fix the issues above and try again.")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

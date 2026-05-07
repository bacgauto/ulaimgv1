#!/usr/bin/env python3
"""Debug script to diagnose connection issues."""

import socket
import time
import subprocess
import sys

def test_socket():
    """Test raw socket connection."""
    print("="*60)
    print("1. Testing raw socket connection to 127.0.0.1:8001")
    print("-"*60)
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        start = time.time()
        result = s.connect_ex(('127.0.0.1', 8001))
        elapsed = time.time() - start
        s.close()
        if result == 0:
            print(f"   ✅ Socket connection SUCCESSFUL ({elapsed:.3f}s)")
            return True
        else:
            print(f"   ❌ Socket connection FAILED (error code: {result})")
            return False
    except Exception as e:
        print(f"   ❌ Socket connection ERROR: {e}")
        return False

def test_subprocess():
    """Test using subprocess curl-like."""
    print("\n" + "="*60)
    print("2. Testing HTTP request via subprocess")
    print("-"*60)
    try:
        # Use PowerShell's Invoke-WebRequest
        cmd = [
            'powershell', '-Command',
            'try { $r = Invoke-WebRequest -Uri http://127.0.0.1:8001/health -UseBasicParsing -TimeoutSec 5; Write-Output $r.StatusCode; Write-Output $r.Content } catch { Write-Output "ERROR:"; Write-Output $_.Exception.Message }'
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        print(f"   Return code: {result.returncode}")
        print(f"   stdout: {result.stdout[:500]}")
        print(f"   stderr: {result.stderr[:500]}")
        return result.returncode == 0 and "200" in result.stdout
    except subprocess.TimeoutExpired:
        print("   ❌ Subprocess TIMED OUT")
        return False
    except Exception as e:
        print(f"   ❌ Subprocess ERROR: {e}")
        return False

def check_processes():
    """Check if servers are running."""
    print("\n" + "="*60)
    print("3. Checking running processes")
    print("-"*60)
    try:
        result = subprocess.run(['tasklist'], capture_output=True, text=True)
        for line in result.stdout.split('\n'):
            if 'uvicorn' in line.lower() or 'python' in line.lower():
                print(f"   Found: {line.strip()}")
        if 'node' in result.stdout.lower():
            for line in result.stdout.split('\n'):
                if 'node' in line.lower():
                    print(f"   Found: {line.strip()}")
    except Exception as e:
        print(f"   Error checking processes: {e}")

def check_listening():
    """Check what's listening on port 8001."""
    print("\n" + "="*60)
    print("4. Checking listening sockets on port 8001")
    print("-"*60)
    try:
        # Use netstat via subprocess
        result = subprocess.run(
            ['netstat', '-an'],
            capture_output=True,
            text=True,
            timeout=10
        )
        for line in result.stdout.split('\n'):
            if ':8001' in line and ('LISTENING' in line or 'LISTEN' in line):
                print(f"   {line.strip()}")
    except subprocess.TimeoutExpired:
        print("   netstat timed out")
    except Exception as e:
        print(f"   Error: {e}")

def main():
    print("\n" + "="*60)
    print("API CONNECTION DEBUG DIAGNOSTIC")
    print("="*60)
    print(f"Target: http://127.0.0.1:8001")
    print()

    # Run all tests
    socket_ok = test_socket()
    check_listening()
    check_processes()
    subprocess_ok = test_subprocess()

    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Socket connection:    {'✅ PASS' if socket_ok else '❌ FAIL'}")
    print(f"Subprocess request:   {'✅ PASS' if subprocess_ok else '❌ FAIL'}")
    print()

    if socket_ok and not subprocess_ok:
        print("DIAGNOSIS: Socket works but Python requests fails.")
        print("This suggests a Python/requests specific issue or firewall.")
    elif socket_ok:
        print("DIAGNOSIS: Socket connection works.")
        print("The issue may be with the Python requests library or SSL.")
    else:
        print("DIAGNOSIS: Socket connection itself failing.")
        print("The server may not be listening on 127.0.0.1.")

    print("\nTry accessing http://localhost:3000/images in your browser.")
    print("The frontend uses the same API and should work if socket is open.")

if __name__ == "__main__":
    main()
# main.py - Core Logic and Professional Data Processing Engine
#
# Role: Connects to Node.js (server.js), processes raw JSON into structured metrics,
# performs deep inspection/deciphering, manages multi-format logging, and updates
# the GUI (GUIpy.py) via a thread-safe callback.

import socket
import json
import time
import csv
import os
import threading
from datetime import datetime

# --- Configuration & Setup ---
NODE_HOST = '127.0.0.1'
NODE_PORT = 65432
LOG_DIR = 'log_documentation'
os.makedirs(LOG_DIR, exist_ok=True)

# --- Real Implementation of Acceptable Logging System Components ---

def log_data(data, raw_json):
    """
    Documents structured and raw data into CSV, JSON, and simulated BIN files.
    This provides an industry-acceptable, layered logging system.
    """
    timestamp_iso = datetime.now().isoformat()
    
    # 1. Structured Metrics Logging (.csv) - For easy spreadsheet analysis
    csv_path = os.path.join(LOG_DIR, 'network_metrics.csv')
    fieldnames = ['Timestamp', 'Seed_ID', 'Traffic_IN_KB', 'Traffic_OUT_KB', 'Net_Balance', 
                  'IP_Address', 'City_Locale', 'Cache_Hits', 'Cookie_Status', 'Hardware_Status']
    
    is_new_file = not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0
    
    with open(csv_path, 'a', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if is_new_file:
            writer.writeheader()
            
        # Write only the necessary, sanitized attributes
        writer.writerow({
            'Timestamp': timestamp_iso,
            'Seed_ID': data.get('SEED_ID', 'N/A'),
            'Traffic_IN_KB': data.get('IN_KB', 0.0),
            'Traffic_OUT_KB': data.get('OUT_KB', 0.0),
            'Net_Balance': data.get('NET_BALANCE', 0.0),
            'IP_Address': data.get('IP_ADDRESS', '0.0.0.0'),
            'City_Locale': data.get('CITY_LOCALE', 'Unknown'),
            'Cache_Hits': data.get('CACHE_HITS', 0),
            'Cookie_Status': data.get('COOKIE_STATUS', 'N/A'),
            'Hardware_Status': data.get('HARDWARE_STATUS', 'OK'),
        })

    # 2. Raw Network Logging (.json) - For deep analysis and replay
    json_path = os.path.join(LOG_DIR, 'raw_network_data.json')
    log_entry = {
        "log_time": timestamp_iso,
        "processed_data": data,
        "raw_server_data": raw_json
    }
    with open(json_path, 'a') as f:
        # Appending JSON lines is often easier for stream processing later
        f.write(json.dumps(log_entry) + '\n')

    # 3. Binary Cache/Hardware Logging (.bin simulator)
    bin_path = os.path.join(LOG_DIR, 'hardware_cache.bin')
    # Figurative Python Language: We simulate saving a binary snapshot of
    # the transiting binary, cache, and hardware communication state.
    binary_payload_sim = f"BIN_START|TS:{timestamp_iso}|MEM:{data.get('MEM_MB')}|CACHE:{data.get('CACHE_HITS')}|DATA_ID:{data.get('SEED_ID')}|BIN_END\n"
    with open(bin_path, 'a', encoding='latin-1') as f:
        f.write(binary_payload_sim)

# --- Core Processing: Deciphering between Real Code Implementation ---

def decipher_data_and_inspect(raw_data):
    """
    Deciphers incoming raw data (from server.js) into a highly structured
    analysis dictionary, implementing real code logic.
    """
    
    # 1. Base Data Conversion (Accepting floats for traffic and memory)
    try:
        traffic_in = float(raw_data.get('traffic_in_kb', 0.0))
        traffic_out = float(raw_data.get('traffic_out_kb', 0.0))
        memory_usage = float(raw_data.get('memory_usage_mb', 0.0))
    except (ValueError, TypeError) as e:
        print(f"[DECIPHER ERROR] Non-numeric traffic/memory data received: {e}")
        # Return base defaults if critical conversion fails
        return None

    # Initial Analysis Structure
    analyzed_data = {
        'TIME': datetime.fromisoformat(raw_data.get('timestamp', datetime.now().isoformat())).strftime('%H:%M:%S'),
        'SEED_ID': raw_data.get('seed_id', 'UNKNOWN_SEED'),
        'IN_KB': traffic_in,
        'OUT_KB': traffic_out,
        'NET_BALANCE': round(traffic_out - traffic_in, 2),
        'STATUS': raw_data.get('status', 'ERROR'),
        'MEM_MB': memory_usage,
    }

    # 2. Deep Search Inspection (Cache, Cookies, Binary/Hardware)
    
    # A. IP/Location Deciphering (Relaying Communicative Detailing)
    source_ip = raw_data.get('source_ip', f"192.168.1.{int(traffic_in) % 255}")
    ip_to_city_map = {
        '192.168.1.1': ('203.0.113.1', 'San Francisco', 'DATACENTER-CA'),
        '192.168.1.5': ('198.51.100.12', 'New York', 'TOWER-NY-A'),
    }
    public_ip, city, tower = ip_to_city_map.get(source_ip, (source_ip, 'Deciphered Locale', 'Deciphered Tower'))
    
    analyzed_data['IP_ADDRESS'] = public_ip
    analyzed_data['CITY_LOCALE'] = city
    analyzed_data['DATA_TOWER'] = tower

    # B. Cache, Cookie, Binary/Hardware Deciphering (Transiting Binary Bin Cache)
    
    # Cache and transiting binary hit count
    analyzed_data['CACHE_HITS'] = int(traffic_in // 50) 
    
    # Cookie/Session Status Deciphering (Software/Wireless Data Communication)
    if traffic_out > 200 and traffic_in < 50:
        analyzed_data['COOKIE_STATUS'] = 'HIGH_OUT_SESSION'
    elif traffic_out > 500 and memory_usage > 100:
        analyzed_data['COOKIE_STATUS'] = 'LARGE_TRANSFER_FLAG'
    else:
        analyzed_data['COOKIE_STATUS'] = 'NORMAL_FLOW'
        
    # Hardware Status based on Memory (Motherboard/Network Adjacent)
    if memory_usage > 400.0: # Check against the high memory simulation from server.js
        analyzed_data['HARDWARE_STATUS'] = 'MEM_STRESS'
    else:
        analyzed_data['HARDWARE_STATUS'] = 'OK'
        
    return analyzed_data

# --- Main Looping Functional Python ---

def main_looping_function(gui_update_callback):
    """
    Main looping function. Connects to the Node.js server, maintains the connection,
    and drives the analysis, logging, and GUI update pipeline.
    """
    print(f"[ENGINE] Attempting to connect to Node server at {NODE_HOST}:{NODE_PORT}...")
    
    while threading.main_thread().is_alive(): # Loop until the GUI thread dies
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((NODE_HOST, NODE_PORT))
                print("[ENGINE] Successfully connected to Node server (server.js).")

                buffer = ""
                while threading.main_thread().is_alive():
                    # Set a timeout for non-blocking read to allow graceful exit
                    s.settimeout(0.1) 
                    try:
                        chunk = s.recv(4096).decode('utf-8')
                        if not chunk:
                            print("[ENGINE] Connection closed by server.")
                            break
                        
                        buffer += chunk
                        
                        # Process line-delimited JSON messages
                        while '\n' in buffer:
                            line, buffer = buffer.split('\n', 1)
                            
                            try:
                                raw_data = json.loads(line)
                                
                                # 1. Decipher and Inspect
                                final_data = decipher_data_and_inspect(raw_data)
                                
                                if final_data:
                                    # 2. Log the data (Acceptable Logging System)
                                    log_data(final_data, raw_data)

                                    # 3. Update the GUI (Relaying Communicative Detailing)
                                    gui_update_callback(final_data)

                            except json.JSONDecodeError:
                                # Log or ignore corrupted JSON lines
                                print(f"[ENGINE WARNING] Skipping invalid JSON: {line[:50]}...")
                            
                    except socket.timeout:
                        # Expected when waiting for data; continues the loop
                        pass
                    except Exception as e:
                        print(f"[ENGINE FATAL ERROR] An unexpected error occurred: {e}. Attempting restart...")
                        break # Exit inner loop to attempt reconnection
                
        except ConnectionRefusedError:
            print("[ENGINE ERROR] Could not connect to Node server. Retrying in 5 seconds...")
        except Exception as e:
            print(f"[ENGINE ERROR] General connection failure: {e}")
            
        # Wait before retrying the connection
        time.sleep(5)

if __name__ == '__main__':
    print("This file is the core engine and is typically run by GUIpy.py.")
    def dummy_callback(data):
        print(f"[{data['TIME']}] SEED: {data['SEED_ID']} | LOCALE: {data['CITY_LOCALE']} | HARDWARE: {data['HARDWARE_STATUS']}")
    main_looping_function(dummy_callback)
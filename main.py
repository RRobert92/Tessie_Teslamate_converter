import os
import requests
from dotenv import load_dotenv
import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime, timezone, timedelta
import logging
import csv
import io

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TessieAPI:
    def __init__(self, api_token):
        self.base_url = "https://api.tessie.com"
        self.headers = {
            "Authorization": f"Bearer {api_token}",
            "Accept": "application/json"
        }

    def get_vehicle(self):
        """Get all vehicles"""
        """
        {
        "id": 1492931520123456,
        "vin": "5YJXCAE43LF123456",
        "id_s": "1492931520123456",
        "color": "string",
        "state": "online",
        "user_id": 1311857,
        "in_service": true,
        "vehicle_id": 1349238573,
        "access_type": "OWNER",
        "api_version": 34,
        "drive_state": {
            "power": 0,
            "speed": "string",
            "heading": 194,
            "latitude": 40.7484,
            "gps_as_of": 1643590638,
            "longitude": 73.9857,
            "timestamp": 1643590652755,
            "native_type": "wgs",
            "shift_state": "P",
            "native_latitude": 40.7484,
            "native_longitude": 73.9857,
            "native_location_supported": 1,
            "active_route_destination": "Empire State Building",
            "active_route_energy_at_arrival": 81,
            "active_route_latitude": -1.123456,
            "active_route_longitude": 1.123456,
            "active_route_miles_to_arrival": 4.12,
            "active_route_minutes_to_arrival": 5.43,
            "active_route_traffic_minutes_delay": 0
        },
        "charge_state": {
            "timestamp": 1643590652755,
            "charge_amps": 12,
            "charge_rate": 0,
            "battery_level": 89,
            "battery_range": 269.01,
            "charger_power": 0,
            "trip_charging": true,
            "charger_phases": "string",
            "charging_state": "Complete",
            "charger_voltage": 0,
            "charge_limit_soc": 90,
            "battery_heater_on": true,
            "charge_port_color": "Off",
            "charge_port_latch": "Engaged",
            "conn_charge_cable": "SAE",
            "est_battery_range": 223.25,
            "fast_charger_type": "MCSingleWireCAN",
            "fast_charger_brand": "<invalid>",
            "charge_energy_added": 4.64,
            "charge_to_max_range": true,
            "ideal_battery_range": 999,
            "time_to_full_charge": 0,
            "charge_limit_soc_max": 100,
            "charge_limit_soc_min": 50,
            "charge_limit_soc_std": 90,
            "fast_charger_present": true,
            "usable_battery_level": 89,
            "charge_enable_request": true,
            "charge_port_door_open": true,
            "charger_pilot_current": 12,
            "preconditioning_times": "weekdays",
            "charge_current_request": 12,
            "charger_actual_current": 0,
            "minutes_to_full_charge": 0,
            "managed_charging_active": true,
            "off_peak_charging_times": "all_week",
            "off_peak_hours_end_time": 375,
            "preconditioning_enabled": true,
            "scheduled_charging_mode": "Off",
            "charge_miles_added_ideal": 4641,
            "charge_miles_added_rated": 14.5,
            "max_range_charge_counter": 0,
            "not_enough_power_to_heat": true,
            "scheduled_departure_time": 1643578200,
            "off_peak_charging_enabled": true,
            "charge_current_request_max": 12,
            "scheduled_charging_pending": true,
            "user_charge_enable_request": "string",
            "managed_charging_start_time": "string",
            "charge_port_cold_weather_mode": "string",
            "scheduled_charging_start_time": "string",
            "managed_charging_user_canceled": true,
            "scheduled_departure_time_minutes": 810,
            "scheduled_charging_start_time_app": 817,
            "supercharger_session_trip_planner": true,
            "pack_current": -0.7,
            "pack_voltage": 419.79,
            "module_temp_min": 25.5,
            "module_temp_max": 26,
            "energy_remaining": 51.26,
            "lifetime_energy_used": 5224.713
        },
        "display_name": "Seneca",
        "gui_settings": {
            "timestamp": 1643590652755,
            "gui_24_hour_time": true,
            "show_range_units": true,
            "gui_range_display": "Rated",
            "gui_distance_units": "mi/hr",
            "gui_charge_rate_units": "kW",
            "gui_temperature_units": "F"
        },
        "option_codes": "AD15MDL3PBSBRENABT37ID3WRF3GS3PBDRLHDV2WW39BAPF0COUSBC3BCH07PC30FC3PFG31GLFRHL31HM31IL31LTPBMR31FM3BRS3HSA3PSTCPSC04SU3CT3CATW00TM00UT3PWR00AU3PAPH3AF00ZCSTMI00CDM0",
        "climate_state": {
            "timestamp": 1643590652755,
            "fan_status": 0,
            "inside_temp": 24.3,
            "defrost_mode": 0,
            "outside_temp": 17.5,
            "is_climate_on": true,
            "battery_heater": true,
            "bioweapon_mode": true,
            "max_avail_temp": 28,
            "min_avail_temp": 15,
            "seat_heater_left": 0,
            "hvac_auto_request": "On",
            "seat_heater_right": 0,
            "is_preconditioning": true,
            "wiper_blade_heater": true,
            "climate_keeper_mode": "off",
            "driver_temp_setting": 22.8,
            "left_temp_direction": 0,
            "side_mirror_heaters": true,
            "is_rear_defroster_on": true,
            "right_temp_direction": 0,
            "is_front_defroster_on": true,
            "seat_heater_rear_left": 0,
            "steering_wheel_heater": true,
            "passenger_temp_setting": 22.8,
            "seat_heater_rear_right": 0,
            "battery_heater_no_power": true,
            "is_auto_conditioning_on": true,
            "seat_heater_rear_center": 0,
            "cabin_overheat_protection": "On",
            "seat_heater_third_row_left": 0,
            "seat_heater_third_row_right": 0,
            "remote_heater_control_enabled": true,
            "allow_cabin_overheat_protection": true,
            "supports_fan_only_cabin_overheat_protection": true
        },
        "vehicle_state": {
            "df": 0,
            "dr": 0,
            "ft": 0,
            "pf": 0,
            "pr": 0,
            "rt": 0,
            "locked": true,
            "odometer": 14096.485641,
            "fd_window": 0,
            "fp_window": 0,
            "rd_window": 0,
            "rp_window": 0,
            "timestamp": 1643590652755,
            "santa_mode": 0,
            "valet_mode": true,
            "api_version": 34,
            "car_version": "2022.4 fae2af490933",
            "media_state": {
            "remote_control_enabled": true
            },
            "sentry_mode": true,
            "remote_start": true,
            "vehicle_name": "Seneca",
            "dashcam_state": "Unavailable",
            "autopark_style": "standard",
            "homelink_nearby": true,
            "is_user_present": true,
            "software_update": {
            "status": "available",
            "version": "2022.4",
            "install_perc": 1,
            "download_perc": 0,
            "expected_duration_sec": 2700
            },
            "speed_limit_mode": {
            "active": true,
            "pin_code_set": true,
            "max_limit_mph": 90,
            "min_limit_mph": 50,
            "current_limit_mph": 84
            },
            "tpms_pressure_fl": "string",
            "tpms_pressure_fr": "string",
            "tpms_pressure_rl": "string",
            "tpms_pressure_rr": "string",
            "autopark_state_v2": "standby",
            "calendar_supported": true,
            "last_autopark_error": "no_error",
            "center_display_state": 0,
            "remote_start_enabled": true,
            "homelink_device_count": 0,
            "sentry_mode_available": true,
            "remote_start_supported": true,
            "smart_summon_available": true,
            "notifications_supported": true,
            "parsed_calendar_supported": true,
            "dashcam_clip_save_available": true,
            "summon_standby_mode_enabled": true
        },
        "backseat_token": "string",
        "vehicle_config": {
            "plg": true,
            "pws": true,
            "rhd": true,
            "car_type": "modelx",
            "seat_type": 0,
            "timestamp": 1643590652755,
            "eu_vehicle": true,
            "roof_color": "None",
            "utc_offset": -28800,
            "wheel_type": "Turbine22Dark",
            "spoiler_type": "Passive",
            "trim_badging": "p100d",
            "driver_assist": "TeslaAP3",
            "headlamp_type": "Led",
            "exterior_color": "Pearl",
            "rear_seat_type": 7,
            "rear_drive_unit": "Large",
            "third_row_seats": "FuturisFoldFlat",
            "car_special_type": "base",
            "charge_port_type": "US",
            "ece_restrictions": true,
            "front_drive_unit": "PermanentMagnet",
            "has_seat_cooling": true,
            "rear_seat_heaters": 3,
            "use_range_badging": true,
            "can_actuate_trunks": true,
            "efficiency_package": "Default",
            "has_air_suspension": true,
            "has_ludicrous_mode": true,
            "interior_trim_type": "AllBlack",
            "sun_roof_installed": 0,
            "default_charge_to_max": true,
            "motorized_charge_port": true,
            "dashcam_clip_save_supported": true,
            "can_accept_navigation_requests": true
        },
        "calendar_enabled": true,
        "backseat_token_updated_at": "string"
        }
        """
        url = f"{self.base_url}/vehicles"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_vehicles(self, vin):
        """Get vehicle by VIN"""
        """
        {
        "results": [
            {
            "vin": "5YJXCAE43LF123456",
            "is_active": true,
            "last_state": {
                "id": 1492931520123456,
                "vin": "5YJXCAE43LF123456",
                "id_s": "1492931520123456",
                "color": "string",
                "state": "online",
                "user_id": 1311857,
                "in_service": true,
                "vehicle_id": 1349238573,
                "access_type": "OWNER",
                "api_version": 34,
                "drive_state": {
                "power": 0,
                "speed": "string",
                "heading": 194,
                "latitude": 40.7484,
                "gps_as_of": 1643590638,
                "longitude": 73.9857,
                "timestamp": 1643590652755,
                "native_type": "wgs",
                "shift_state": "P",
                "native_latitude": 40.7484,
                "native_longitude": 73.9857,
                "native_location_supported": 1
                },
                "charge_state": {
                "timestamp": 1643590652755,
                "charge_amps": 12,
                "charge_rate": 0,
                "battery_level": 89,
                "battery_range": 269.01,
                "charger_power": 0,
                "trip_charging": true,
                "charger_phases": "string",
                "charging_state": "Complete",
                "charger_voltage": 0,
                "charge_limit_soc": 90,
                "battery_heater_on": true,
                "charge_port_color": "Off",
                "charge_port_latch": "Engaged",
                "conn_charge_cable": "SAE",
                "est_battery_range": 223.25,
                "fast_charger_type": "MCSingleWireCAN",
                "fast_charger_brand": "<invalid>",
                "charge_energy_added": 4.64,
                "charge_to_max_range": true,
                "ideal_battery_range": 999,
                "time_to_full_charge": 0,
                "charge_limit_soc_max": 100,
                "charge_limit_soc_min": 50,
                "charge_limit_soc_std": 90,
                "fast_charger_present": true,
                "usable_battery_level": 89,
                "charge_enable_request": true,
                "charge_port_door_open": true,
                "charger_pilot_current": 12,
                "preconditioning_times": "weekdays",
                "charge_current_request": 12,
                "charger_actual_current": 0,
                "minutes_to_full_charge": 0,
                "managed_charging_active": true,
                "off_peak_charging_times": "all_week",
                "off_peak_hours_end_time": 375,
                "preconditioning_enabled": true,
                "scheduled_charging_mode": "Off",
                "charge_miles_added_ideal": 4641,
                "charge_miles_added_rated": 14.5,
                "max_range_charge_counter": 0,
                "not_enough_power_to_heat": true,
                "scheduled_departure_time": 1643578200,
                "off_peak_charging_enabled": true,
                "charge_current_request_max": 12,
                "scheduled_charging_pending": true,
                "user_charge_enable_request": "string",
                "managed_charging_start_time": "string",
                "charge_port_cold_weather_mode": "string",
                "scheduled_charging_start_time": "string",
                "managed_charging_user_canceled": true,
                "scheduled_departure_time_minutes": 810,
                "scheduled_charging_start_time_app": 817,
                "supercharger_session_trip_planner": true
                },
                "display_name": "Seneca",
                "gui_settings": {
                "timestamp": 1643590652755,
                "gui_24_hour_time": true,
                "show_range_units": true,
                "gui_range_display": "Rated",
                "gui_distance_units": "mi/hr",
                "gui_charge_rate_units": "kW",
                "gui_temperature_units": "F"
                },
                "option_codes": "AD15MDL3PBSBRENABT37ID3WRF3GS3PBDRLHDV2WW39BAPF0COUSBC3BCH07PC30FC3PFG31GLFRHL31HM31IL31LTPBMR31FM3BRS3HSA3PSTCPSC04SU3CT3CATW00TM00UT3PWR00AU3PAPH3AF00ZCSTMI00CDM0",
                "climate_state": {
                "timestamp": 1643590652755,
                "fan_status": 0,
                "inside_temp": 24.3,
                "defrost_mode": 0,
                "outside_temp": 17.5,
                "is_climate_on": true,
                "battery_heater": true,
                "bioweapon_mode": true,
                "max_avail_temp": 28,
                "min_avail_temp": 15,
                "seat_heater_left": 0,
                "hvac_auto_request": "On",
                "seat_heater_right": 0,
                "is_preconditioning": true,
                "wiper_blade_heater": true,
                "climate_keeper_mode": "off",
                "driver_temp_setting": 22.8,
                "left_temp_direction": 0,
                "side_mirror_heaters": true,
                "is_rear_defroster_on": true,
                "right_temp_direction": 0,
                "is_front_defroster_on": true,
                "seat_heater_rear_left": 0,
                "steering_wheel_heater": true,
                "passenger_temp_setting": 22.8,
                "seat_heater_rear_right": 0,
                "battery_heater_no_power": true,
                "is_auto_conditioning_on": true,
                "seat_heater_rear_center": 0,
                "cabin_overheat_protection": "On",
                "seat_heater_third_row_left": 0,
                "seat_heater_third_row_right": 0,
                "remote_heater_control_enabled": true,
                "allow_cabin_overheat_protection": true,
                "supports_fan_only_cabin_overheat_protection": true
                },
                "vehicle_state": {
                "df": 0,
                "dr": 0,
                "ft": 0,
                "pf": 0,
                "pr": 0,
                "rt": 0,
                "locked": true,
                "odometer": 14096.485641,
                "fd_window": 0,
                "fp_window": 0,
                "rd_window": 0,
                "rp_window": 0,
                "timestamp": 1643590652755,
                "santa_mode": 0,
                "valet_mode": true,
                "api_version": 34,
                "car_version": "2022.4 fae2af490933",
                "media_state": {
                    "remote_control_enabled": true
                },
                "sentry_mode": true,
                "remote_start": true,
                "vehicle_name": "Seneca",
                "dashcam_state": "Unavailable",
                "autopark_style": "standard",
                "homelink_nearby": true,
                "is_user_present": true,
                "software_update": {
                    "status": "available",
                    "version": "2022.4",
                    "install_perc": 1,
                    "download_perc": 0,
                    "expected_duration_sec": 2700
                },
                "speed_limit_mode": {
                    "active": true,
                    "pin_code_set": true,
                    "max_limit_mph": 90,
                    "min_limit_mph": 50,
                    "current_limit_mph": 84
                },
                "tpms_pressure_fl": "string",
                "tpms_pressure_fr": "string",
                "tpms_pressure_rl": "string",
                "tpms_pressure_rr": "string",
                "autopark_state_v2": "standby",
                "calendar_supported": true,
                "last_autopark_error": "no_error",
                "center_display_state": 0,
                "remote_start_enabled": true,
                "homelink_device_count": 0,
                "sentry_mode_available": true,
                "remote_start_supported": true,
                "smart_summon_available": true,
                "notifications_supported": true,
                "parsed_calendar_supported": true,
                "dashcam_clip_save_available": true,
                "summon_standby_mode_enabled": true
                },
                "backseat_token": "string",
                "vehicle_config": {
                "plg": true,
                "pws": true,
                "rhd": true,
                "car_type": "modelx",
                "seat_type": 0,
                "timestamp": 1643590652755,
                "eu_vehicle": true,
                "roof_color": "None",
                "utc_offset": -28800,
                "wheel_type": "Turbine22Dark",
                "spoiler_type": "Passive",
                "trim_badging": "p100d",
                "driver_assist": "TeslaAP3",
                "headlamp_type": "Led",
                "exterior_color": "Pearl",
                "rear_seat_type": 7,
                "rear_drive_unit": "Large",
                "third_row_seats": "FuturisFoldFlat",
                "car_special_type": "base",
                "charge_port_type": "US",
                "ece_restrictions": true,
                "front_drive_unit": "PermanentMagnet",
                "has_seat_cooling": true,
                "rear_seat_heaters": 3,
                "use_range_badging": true,
                "can_actuate_trunks": true,
                "efficiency_package": "Default",
                "has_air_suspension": true,
                "has_ludicrous_mode": true,
                "interior_trim_type": "AllBlack",
                "sun_roof_installed": 0,
                "default_charge_to_max": true,
                "motorized_charge_port": true,
                "dashcam_clip_save_supported": true,
                "can_accept_navigation_requests": true
                },
                "calendar_enabled": true,
                "backseat_token_updated_at": "string"
            }
            }
        ]
        }
        """
        url = f"{self.base_url}/{vin}/vehicles"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()

    def get_historical_states(self, vin, **params):
        """Get historical states for a vehicle"""
        """EXAMPLE:
        {
        "results": [
            {
            "id": 9271662515,
            "timestamp": 1644010150,
            "state": "online",
            "charging_state": "Charging",
            "shift_state": "P",
            "version": "2022.4",
            "battery_level": 88,
            "usable_battery_level": 88,
            "battery_range": 266.69,
            "est_battery_range": 221.31,
            "ideal_battery_range": 999,
            "latitude": 40.7484,
            "longitude": 73.9857,
            "elevation": null,
            "heading": 213,
            "speed": null,
            "power": 0,
            "odometer": 14096.5,
            "charge_rate": 2,
            "charger_actual_current": 12,
            "charger_power": 1,
            "charger_phases": 1,
            "charger_voltage": 118,
            "charge_miles_added_rated": 1.5,
            "charge_miles_added_ideal": 422,
            "is_climate_on": 0,
            "is_preconditioning": 0,
            "battery_heater_on": 0,
            "inside_temp": 37.7,
            "outside_temp": 20.5,
            "left_temp_direction": 0,
            "right_temp_direction": 0,
            "df": 0,
            "dr": 0,
            "ft": 0,
            "pf": 0,
            "pr": 0,
            "rt": 0,
            "locked": 1,
            "fd_window": 0,
            "fp_window": 0,
            "rd_window": 0,
            "rp_window": 0,
            "sentry_mode": 0,
            "valet_mode": 0
            },
            {
            "id": 9271668763,
            "timestamp": 1644010160,
            "state": "online",
            "charging_state": "Charging",
            "shift_state": "P",
            "version": "2022.4",
            "battery_level": 88,
            "usable_battery_level": 88,
            "battery_range": 266.69,
            "est_battery_range": 221.31,
            "ideal_battery_range": 999,
            "latitude": 40.7484,
            "longitude": 73.9857,
            "elevation": null,
            "heading": 213,
            "speed": null,
            "power": 0,
            "odometer": 14096.5,
            "charge_rate": 1,
            "charger_actual_current": 12,
            "charger_power": 1,
            "charger_phases": 1,
            "charger_voltage": 119,
            "charge_miles_added_rated": 1.5,
            "charge_miles_added_ideal": 422,
            "is_climate_on": 0,
            "is_preconditioning": 0,
            "battery_heater_on": 0,
            "inside_temp": 37.8,
            "outside_temp": 20.5,
            "left_temp_direction": 0,
            "right_temp_direction": 0,
            "df": 0,
            "dr": 0,
            "ft": 0,
            "pf": 0,
            "pr": 0,
            "rt": 0,
            "locked": 1,
            "fd_window": 0,
            "fp_window": 0,
            "rd_window": 0,
            "rp_window": 0,
            "sentry_mode": 0,
            "valet_mode": 0
            },
            {
            "id": 9271676809,
            "timestamp": 1644010170,
            "state": "online",
            "charging_state": "Charging",
            "shift_state": "P",
            "version": "2022.4",
            "battery_level": 88,
            "usable_battery_level": 88,
            "battery_range": 266.69,
            "est_battery_range": 221.31,
            "ideal_battery_range": 999,
            "latitude": 40.7484,
            "longitude": 73.9857,
            "elevation": null,
            "heading": 213,
            "speed": null,
            "power": 0,
            "odometer": 14096.5,
            "charge_rate": 1,
            "charger_actual_current": 12,
            "charger_power": 1,
            "charger_phases": 1,
            "charger_voltage": 118,
            "charge_miles_added_rated": 1.5,
            "charge_miles_added_ideal": 422,
            "is_climate_on": 0,
            "is_preconditioning": 0,
            "battery_heater_on": 0,
            "inside_temp": 37.7,
            "outside_temp": 20.5,
            "left_temp_direction": 0,
            "right_temp_direction": 0,
            "df": 0,
            "dr": 0,
            "ft": 0,
            "pf": 0,
            "pr": 0,
            "rt": 0,
            "locked": 1,
            "fd_window": 0,
            "fp_window": 0,
            "rd_window": 0,
            "rp_window": 0,
            "sentry_mode": 0,
            "valet_mode": 0
            }
        ]
        }
        """
        default_params = {'distance_format': 'km', 'temperature_format': 'c'}
        default_params.update(params)
        url = f"{self.base_url}/{vin}/states"
        response = requests.get(url, headers=self.headers, params=default_params)
        response.raise_for_status()
        content_type = response.headers.get('content-type', '').lower()
        if 'json' in content_type:
            return response.json()
        elif 'csv' in content_type or 'text' in content_type:
            # Parse as CSV
            csv_data = response.text
            reader = csv.DictReader(io.StringIO(csv_data))
            results = list(reader)
            return {'results': results}
        else:
            # Try JSON first, fallback to CSV
            try:
                return response.json()
            except ValueError:
                csv_data = response.text
                reader = csv.DictReader(io.StringIO(csv_data))
                results = list(reader)
                return {'results': results}

    def get_battert(self, vin):
        """Get battery info for a vehicle"""
        """
        EXAMPLE:
        {
        "timestamp": 1710785350,
        "battery_level": 89.828,
        "battery_range": 273.47,
        "ideal_battery_range": 273.47,
        "phantom_drain_percent": 1,
        "energy_remaining": 85.5,
        "lifetime_energy_used": 3266.888,
        "pack_current": -0.6,
        "pack_voltage": 451.61,
        "module_temp_min": 20.5,
        "module_temp_max": 21
        }
        """
        url = f"{self.base_url}/{vin}/battery"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_battery_history(self, **params):
        """Get battery history for a vehicle
        params musts have 'from' and 'to' Unix timestamp in seconds."""
        """
        EXAMPLE:
        {
        "results": [
            {
            "vin": "5YJXCAE43LF123456",
            "plate": "VT782CE",
            "odometer": 16380.9,
            "max_range": 303.48,
            "max_ideal_range": 1196,
            "capacity": 96.7,
            "original_capacity": 97.15,
            "degradation_percent": 0.5,
            "health_percent": 99.5
            }
        ]
        }

        """
        default_params = {'distance_format': 'km'}
        default_params.update(params)
        url = f"{self.base_url}/battery_health"
        response = requests.get(url, headers=self.headers, params=default_params)
        response.raise_for_status()
        return response.json()

    def get_battery_health_measurements(self, vin, **params):
        """Get battery health measurements for a vehicle
        params musts have 'from' and 'to' Unix timestamp in seconds."""
        """
        EXAMPLE:
        {
        "result": {
            "max_range": 303.35,
            "max_ideal_range": 255.12,
            "capacity": 96.79
        }
        }
        """
        url = f"{self.base_url}/{vin}/battery_health"
        default_params = {'distance_format': 'km'}
        default_params.update(params)
        response = requests.get(url, headers=self.headers, params=default_params)
        response.raise_for_status()
        return response.json()

    def get_location(self, vin):
        """Get location for a vehicle"""
        """
        EXAMPLE:
        {
        "latitude": 37.4929681,
        "longitude": -121.9453489,
        "address": "45500 Fremont Blvd, Fremont, California 94538, United States",
        "saved_location": "Work"
        }
        """
        url = f"{self.base_url}/{vin}/location"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_drives(self, vin, **params):
        """Get drives for a vehicle"""
        """
        EXAMPLE:
        {
        "results": [
            {
            "id": 1363162,
            "started_at": 1628960959,
            "ended_at": 1628970656,
            "starting_location": "8055 Dean Martin Drive, Las Vegas, Nevada 89139, United States",
            "starting_latitude": 36.042928,
            "starting_longitude": -115.187801,
            "ending_location": "Cataba Road, Hesperia, California 92344, United States",
            "ending_latitude": 34.42468,
            "ending_longitude": -117.385746,
            "starting_battery": 97,
            "ending_battery": 21,
            "average_inside_temperature": 20.23,
            "average_outside_temperature": 34.94,
            "average_speed": 73,
            "max_speed": 90,
            "rated_range_used": 230.45,
            "odometer_distance": 185.9,
            "autopilot_distance": 174.6,
            "energy_used": 73.28,
            "tag": "Personal"
            }
        ]
        }
        """
        default_params = {'distance_format': 'km', 'temperature_format': 'c'}
        default_params.update(params)
        url = f"{self.base_url}/{vin}/drives"
        response = requests.get(url, headers=self.headers, params=default_params)
        response.raise_for_status()
        return response.json()

    def get_drive_path(self, vin, **params):
        """Get drive path for a vehicle"""
        """
        EXAMPLE"
        {
        "results": [
            {
            "timestamp": 1728191237,
            "latitude": 40.73061,
            "longitude": -73.935242,
            "heading": 116,
            "battery_level": 79,
            "speed": 18,
            "odometer": 1234.56,
            "autopilot": "Standby"
            },
            {
            "timestamp": 1728191268,
            "latitude": 40.73061,
            "longitude": -73.935242,
            "heading": 109,
            "battery_level": 79,
            "speed": 10,
            "odometer": 1235.67,
            "autopilot": "Standby"
            },
            {
            "timestamp": 1728191299,
            "latitude": 40.73061,
            "longitude": -73.935242,
            "heading": 118,
            "battery_level": 78,
            "speed": 5,
            "odometer": 1236.78,
            "autopilot": "Off"
            }
        ]
        }
        """
        default_params = {'details': 'true', 'simplify': 'true'}
        default_params.update(params)
        url = f"{self.base_url}/{vin}/path"
        response = requests.get(url, headers=self.headers, params=default_params)
        response.raise_for_status()
        return response.json()

    def get_charges(self, vin, **params):
        """Get charges for a vehicle
                params musts have 'from' and 'to' Unix timestamp in seconds."""
        """
        EXAMPLE:
        {
        "results": [
            {
            "id": 434159,
            "started_at": 1628906796,
            "ended_at": 1628911246,
            "location": "South Las Vegas Boulevard, Las Vegas, Nevada 89119, United States",
            "latitude": 36.070656,
            "longitude": -115.172968,
            "is_supercharger": true,
            "odometer": 12345.67,
            "energy_added": 81.41,
            "energy_used": 81.5,
            "miles_added": 256,
            "miles_added_ideal": 512,
            "starting_battery": 11,
            "ending_battery": 96,
            "cost": 0
            }
        ]
        }
        """
        default_params = {'distance_format': 'km'}
        default_params.update(params)
        url = f"{self.base_url}/{vin}/charges"
        response = requests.get(url, headers=self.headers, params=default_params)
        response.raise_for_status()
        return response.json()
    
    def get_charging_invoices(self, **params):
        """Get charging invoices for a vehicle
                params musts have 'from' and 'to' Unix timestamp in seconds."""
        """
        EXAMPLE:
        {
        "results": [
            {
            "id": 242345313,
            "started_at": 1699829921,
            "ended_at": 1699833374,
            "invoice_number": "3000P0085545388",
            "vin": "7SA3CBE6XPF123456",
            "location": "Yuma, AZ - South Fortuna Road",
            "energy_used": 70,
            "idle_minutes": 0,
            "charging_fees": 24.5,
            "idle_fees": 0,
            "total_cost": 24.5,
            "cost_per_kwh": 0.35,
            "currency": "USD",
            "invoice_url": "https://tesla.com/teslaaccount/charging/invoice/f4d990ab-f32f-4965-8f61-6e7603714a41"
            },
            {
            "id": 242281757,
            "started_at": 1699818910,
            "ended_at": 1699821672,
            "invoice_number": "3000P0085503265",
            "vin": "7SA3CBE6XPF123456",
            "location": "Tempe, AZ",
            "energy_used": 72,
            "idle_minutes": 0,
            "charging_fees": 18.72,
            "idle_fees": 0,
            "total_cost": 18.72,
            "cost_per_kwh": 0.26,
            "currency": "USD",
            "invoice_url": "https://tesla.com/teslaaccount/charging/invoice/ae422c93-7e86-43d3-a24f-58f0604a1b06"
            }
        ]
        }
        """
        url = f"{self.base_url}/charging_invoices"
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()
    
    def get_idles(self, vin, **params):
        """Get idles for a vehicle
                params musts have 'from' and 'to' Unix timestamp in seconds."""
        """
        EXAMPLE:
        
        {
        "results": [
            {
            "id": 1393231,
            "started_at": 1626454383,
            "ended_at": 1626461947,
            "location": "8055 Dean Martin Drive, Las Vegas, Nevada 89139, United States",
            "latitude": 36.042928,
            "longitude": -115.187801,
            "starting_battery": 66,
            "ending_battery": 63,
            "rated_range_used": 8.29,
            "climate_fraction": 1,
            "sentry_fraction": 0,
            "energy_used": 2.64
            }
        ]
        }
        """
        url = f"{self.base_url}/{vin}/idles"
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()

    def get_tire_pressure(self, vin, **params):
        """Get tire pressure for a vehicle
                params musts have 'from' and 'to' Unix timestamp in seconds."""
        """
        {
        "front_left": 2.275,
        "front_right": 2.325,
        "rear_left": 2.4,
        "rear_right": 2.425,
        "front_left_status": "low",
        "front_right_status": "low",
        "rear_left_status": "low",
        "rear_right_status": "low",
        "timestamp": 1645131216
        }
        """
        url = f"{self.base_url}/{vin}/tire_pressure"
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()
    
class TeslaMateDB:
    def __init__(self, db_config):
        db_config_with_timeout = db_config.copy()
        db_config_with_timeout['connect_timeout'] = 10  # 10 seconds timeout
        self.conn = psycopg2.connect(**db_config_with_timeout)
        self.conn.autocommit = False

    def insert_car(self, car_data):
        """Insert or update car data"""
        logger.info(f"Inserting car with data keys: {list(car_data.keys())}")
        try:
            name = car_data.get('display_name', car_data.get('vehicle_name', 'Unknown'))
            logger.info(f"Using name: {name}")
        except Exception as e:
            logger.error(f"Error getting name: {e}")
            raise
        # Extract data from nested structure
        last_state = car_data.get('last_state', {})
        vehicle_config = last_state.get('vehicle_config', {})
        vehicle_state = last_state.get('vehicle_state', {})

        name = vehicle_state.get('vehicle_name', car_data.get('display_name', 'Unknown'))
        model = vehicle_config.get('car_type')
        trim_badging = vehicle_config.get('trim_badging')
        # For eid, use a placeholder since it's required
        eid = car_data.get('vehicle_id') or 0

        now = datetime.now(timezone.utc)
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO cars (name, vin, eid, vid, model, trim_badging, exterior_color, wheel_type, spoiler_type, inserted_at, updated_at, settings_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (vin) DO UPDATE SET
                    name = EXCLUDED.name,
                    eid = EXCLUDED.eid,
                    vid = EXCLUDED.vid,
                    model = EXCLUDED.model,
                    trim_badging = EXCLUDED.trim_badging,
                    exterior_color = EXCLUDED.exterior_color,
                    wheel_type = EXCLUDED.wheel_type,
                    spoiler_type = EXCLUDED.spoiler_type,
                    updated_at = EXCLUDED.updated_at
                RETURNING id
            """, (
                name,
                car_data['vin'],
                eid,
                eid,  # vid same as eid for now
                model,
                trim_badging,
                vehicle_config.get('exterior_color'),
                vehicle_config.get('wheel_type'),
                vehicle_config.get('spoiler_type'),
                now,
                now,
                1  # settings_id, assuming default settings exist
            ))
            car_id = cur.fetchone()[0]
        self.conn.commit()
        return car_id

    def insert_drive(self, drive_data, car_id):
        """Insert drive data"""
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO drives (car_id, start_date, end_date, outside_temp_avg, speed_max, power_max, power_min, start_ideal_range_km, end_ideal_range_km, start_rated_range_km, end_rated_range_km, start_km, end_km, distance, duration_min, inside_temp_avg, start_address_id, end_address_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                car_id,
                datetime.fromtimestamp(drive_data['started_at'], tz=timezone.utc),
                datetime.fromtimestamp(drive_data['ended_at'], tz=timezone.utc),
                drive_data.get('average_outside_temperature'),
                drive_data.get('max_speed'),
                None,  # power_max
                None,  # power_min
                None,  # start_ideal_range_km
                None,  # end_ideal_range_km
                None,  # start_rated_range_km
                None,  # end_rated_range_km
                drive_data.get('odometer_distance'),  # start_km approx
                drive_data.get('odometer_distance'),  # end_km approx
                drive_data.get('odometer_distance'),
                (drive_data['ended_at'] - drive_data['started_at']) // 60,
                drive_data.get('average_inside_temperature'),
                None,  # start_address_id
                None   # end_address_id
            ))
        self.conn.commit()

    def insert_charge(self, charge_data, car_id):
        """Insert charge data"""
        position_id = None
        if 'latitude' in charge_data and 'longitude' in charge_data:
            # Insert position for charge location
            position_data = {
                'timestamp': charge_data['started_at'],  # use started_at for position date
                'latitude': charge_data['latitude'],
                'longitude': charge_data['longitude'],
                'odometer': charge_data.get('odometer'),
                'battery_level': charge_data.get('starting_battery'),
                'usable_battery_level': charge_data.get('starting_battery'),
            }
            position_id = self.insert_position_get_id(position_data, car_id)

        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO charging_processes (start_date, end_date, charge_energy_added, start_ideal_range_km, end_ideal_range_km, start_battery_level, end_battery_level, duration_min, outside_temp_avg, car_id, position_id, address_id, start_rated_range_km, end_rated_range_km, geofence_id, charge_energy_used, cost)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                datetime.fromtimestamp(charge_data['started_at'], tz=timezone.utc),
                datetime.fromtimestamp(charge_data['ended_at'], tz=timezone.utc),
                charge_data.get('energy_added'),
                None,  # start_ideal_range_km
                None,  # end_ideal_range_km
                charge_data.get('starting_battery'),
                charge_data.get('ending_battery'),
                (charge_data['ended_at'] - charge_data['started_at']) // 60,
                None,  # outside_temp_avg
                car_id,
                position_id,
                None,  # address_id
                None,  # start_rated_range_km
                None,  # end_rated_range_km
                None,  # geofence_id
                charge_data.get('energy_used'),
                charge_data.get('cost')
            ))
        self.conn.commit()

    def insert_position_get_id(self, position_data, car_id):
        """Insert position and return ID"""
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO positions (car_id, date, latitude, longitude, speed, power, odometer, ideal_battery_range_km, est_battery_range_km, rated_battery_range_km, battery_level, usable_battery_level, battery_heater_on, battery_heater, inside_temp, outside_temp, fan_status, driver_temp_setting, passenger_temp_setting, is_climate_on, is_rear_defroster_on, is_front_defroster_on, battery_heater_no_power, tpms_pressure_fl, tpms_pressure_fr, tpms_pressure_rl, tpms_pressure_rr)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id
            """, (
                car_id,
                datetime.fromtimestamp(position_data['timestamp'], tz=timezone.utc),
                position_data.get('latitude'),
                position_data.get('longitude'),
                position_data.get('speed'),
                position_data.get('power'),
                position_data.get('odometer'),
                position_data.get('ideal_battery_range'),
                position_data.get('est_battery_range'),
                position_data.get('battery_range'),
                position_data.get('battery_level'),
                position_data.get('usable_battery_level'),
                bool(position_data.get('battery_heater_on')),
                None,  # battery_heater
                position_data.get('inside_temp'),
                position_data.get('outside_temp'),
                position_data.get('fan_status'),
                position_data.get('driver_temp_setting'),
                position_data.get('passenger_temp_setting'),
                bool(position_data.get('is_climate_on')),
                bool(position_data.get('is_rear_defroster_on')),
                bool(position_data.get('is_front_defroster_on')),
                bool(position_data.get('battery_heater_no_power')),
                position_data.get('tpms_pressure_fl'),
                position_data.get('tpms_pressure_fr'),
                position_data.get('tpms_pressure_rl'),
                position_data.get('tpms_pressure_rr')
            ))
            position_id = cur.fetchone()[0]
        self.conn.commit()
        return position_id

    def insert_position(self, position_data, car_id):
        """Insert position data"""
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO positions (car_id, date, latitude, longitude, speed, power, odometer, ideal_battery_range_km, est_battery_range_km, rated_battery_range_km, battery_level, usable_battery_level, battery_heater_on, battery_heater, inside_temp, outside_temp, fan_status, driver_temp_setting, passenger_temp_setting, is_climate_on, is_rear_defroster_on, is_front_defroster_on, battery_heater_no_power, tpms_pressure_fl, tpms_pressure_fr, tpms_pressure_rl, tpms_pressure_rr)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                car_id,
                datetime.fromtimestamp(position_data['timestamp'], tz=timezone.utc),
                position_data.get('latitude'),
                position_data.get('longitude'),
                position_data.get('speed'),
                position_data.get('power'),
                position_data.get('odometer'),
                position_data.get('ideal_battery_range'),
                position_data.get('est_battery_range'),
                position_data.get('battery_range'),
                position_data.get('battery_level'),
                position_data.get('usable_battery_level'),
                bool(position_data.get('battery_heater_on')),
                None,  # battery_heater
                position_data.get('inside_temp'),
                position_data.get('outside_temp'),
                position_data.get('fan_status'),
                position_data.get('driver_temp_setting'),
                position_data.get('passenger_temp_setting'),
                bool(position_data.get('is_climate_on')),
                bool(position_data.get('is_rear_defroster_on')),
                bool(position_data.get('is_front_defroster_on')),
                bool(position_data.get('battery_heater_no_power')),
                position_data.get('tpms_pressure_fl'),
                position_data.get('tpms_pressure_fr'),
                position_data.get('tpms_pressure_rl'),
                position_data.get('tpms_pressure_rr')
            ))
        self.conn.commit()

    def insert_state(self, state_data, car_id):
        """Insert state data"""
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO states (car_id, start_date, end_date, state)
                VALUES (%s, %s, %s, %s)
            """, (
                car_id,
                datetime.fromtimestamp(state_data['timestamp'], tz=timezone.utc),
                datetime.fromtimestamp(state_data['timestamp'], tz=timezone.utc),  # end_date same as start for point in time
                state_data.get('state')
            ))
        self.conn.commit()

    def close(self):
        self.conn.close()

def main():
    print("Starting Tessie to TeslaMate converter...")
    logger.info("Starting Tessie to TeslaMate converter...")

    # Configuration
    api_token = os.getenv('TESSIE_API_TOKEN')
    if not api_token or api_token == 'your_tessie_api_token_here':
        logger.error("TESSIE_API_TOKEN environment variable not set or using placeholder value")
        print("ERROR: Please set your TESSIE_API_TOKEN in the .env file")
        return

    db_config = {
        'host': os.getenv('DB_HOST'),
        'port': os.getenv('DB_PORT'),
        'database': os.getenv('DB_NAME'),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD')
    }

    # Initialize API and DB
    api = TessieAPI(api_token)
    logger.info("Database connection establishing...")
    db = TeslaMateDB(db_config)
    try:
        logger.info("Database connection established")
        # Get vehicles
        logger.info("Fetching vehicles from Tessie API...")
        vehicles_response = api.get_vehicle()
        logger.info(f"Found {len(vehicles_response['results'])} vehicle(s)")

        for vehicle in vehicles_response['results']:
            logger.info(f"Processing vehicle: {vehicle.get('vin', 'Unknown VIN')} (vehicle.get('vehicle_name', 'Unknown')))")
            logger.info(f"Vehicle data: {vehicle}")

            # Insert car data
            logger.info("Inserting car data...")
            try:
                car_id = db.insert_car(vehicle)
                logger.info(f"Car inserted with ID: {car_id}")
            except Exception as e:
                logger.error(f"Error inserting car: {e}")
                raise

            # Get drives
            logger.info("Fetching drives...")
            drives = api.get_drives(vehicle['vin'])
            logger.info(f"Found {len(drives['results'])} drive(s)")
            for i, drive in enumerate(drives['results'], 1):
                logger.info(f"Inserting drive {i}/{len(drives['results'])}: {datetime.fromtimestamp(drive['started_at'], tz=timezone.utc)}")
                db.insert_drive(drive, car_id)

            # Define time range for additional data
            from_time = int((datetime.now() - timedelta(days=30)).timestamp())
            to_time = int(datetime.now().timestamp())

            # Get charges
            logger.info("Fetching charges...")
            charges = api.get_charges(vehicle['vin'])
            logger.info(f"Found {len(charges['results'])} charge(s)")
            for i, charge in enumerate(charges['results'], 1):
                logger.info(f"Inserting charge {i}/{len(charges['results'])}: {datetime.fromtimestamp(charge['started_at'], tz=timezone.utc)}")
                db.insert_charge(charge, car_id)

            # Skip historical states due to API format issues
            logger.info("Skipping historical states due to API compatibility issues")

            # Get battery health measurements
            logger.info("Fetching battery health measurements...")
            battery_health = api.get_battery_health_measurements(vehicle['vin'], **{'from': from_time, 'to': to_time})
            logger.info(f"Found {len(battery_health.get('results', []))} battery health measurements")

            # Get charging invoices
            logger.info("Fetching charging invoices...")
            invoices = api.get_charging_invoices(**{'from': from_time, 'to': to_time})
            logger.info(f"Found {len(invoices.get('results', []))} charging invoices")

            # Get idles
            logger.info("Fetching idles...")
            idles = api.get_idles(vehicle['vin'], **{'from': from_time, 'to': to_time})
            logger.info(f"Found {len(idles.get('results', []))} idles")
            for idle in idles.get('results', []):
                if 'latitude' in idle and 'longitude' in idle:
                    position_data = {
                        'timestamp': idle['started_at'],
                        'latitude': idle['latitude'],
                        'longitude': idle['longitude'],
                        'battery_level': idle.get('starting_battery'),
                        'usable_battery_level': idle.get('starting_battery'),
                        'speed': 0,  # idle
                    }
                    db.insert_position(position_data, car_id)

            # Get tire pressure
            logger.info("Fetching tire pressure...")
            tire_pressure = api.get_tire_pressure(vehicle['vin'], **{'from': from_time, 'to': to_time})
            if isinstance(tire_pressure, list):
                logger.info(f"Found {len(tire_pressure)} tire pressure records")
            else:
                logger.info(f"Found {len(tire_pressure.get('results', []))} tire pressure records")

            # Get current location
            logger.info("Fetching current location...")
            location = api.get_location(vehicle['vin'])
            logger.info(f"Current location: {location}")

            # Get battery info
            logger.info("Fetching battery info...")
            battery = api.get_battert(vehicle['vin'])
            logger.info(f"Battery info: {battery}")

            # Get battery history (global)
            logger.info("Fetching battery history...")
            battery_hist = api.get_battery_history(**{'from': from_time, 'to': to_time})
            logger.info(f"Battery history: {battery_hist}")

        logger.info("Data extraction and insertion completed successfully!")

    except Exception as e:
        logger.error(f"Error: {e}")
        db.conn.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()

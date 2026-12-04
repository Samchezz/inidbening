import sys
import time
import json

import lvgl as lv
import network

import wifi

from board_lvgl import start_board
from debug_log import log
from tile_colors import apply_tile_colors
from trafiklabb import get_filtered_departures


from secrets import WIFI_SSID, WIFI_PASSWORD

class Application:
    def __init__(self):
        self.display, self.touch, self.handler = start_board()
        self.wifi = wifi.Wifi()
        self.load_stops()
        self.create_ui()
        self.update_departures()
        self.departures_updates = lv.timer_create(self.update_departures, 60000, None)
        log("student application ready")

    def load_stops(self):
        try:
            with open ("karlskrona_stops_app.json", encoding="utf-8") as file:
                self.stops = json.load(file)

            self.selected_stop_id = self.stops[0]["id"]
            self.selected_stop_name = self.stops[0]["name"]

            log("Loaded %d stops" % len(self.stops))

        except Exception as error:
            self.stops = []
            self.selected_stop_id = None
            self.selected_stop_name = "No stop selected"

            log("Could not load stops: %r" % (error,))

    def search_stops(self, search_text):
        search_text = search_text.lower().strip()

        results = []

        for stop in self.stops:
            if search_text in stop["name"].lower():
                results.append(stop)

        return results

    def on_stop_search_focus(self, event):
        self.keyboard.set_textarea(self.stop_search)
        self.keyboard.remove_flag(lv.obj.FLAG.HIDDEN)


    def on_keyboard_event(self, event):
        self.keyboard.add_flag(lv.obj.FLAG.HIDDEN)
        self.keyboard.set_textarea(None)
    
    def on_stop_search(self, _event):
        search_text = self.stop_search.get_text()

        # Clear previous results
        self.stop_results.clean()

        if not search_text.strip():
            self.stop_results.set_size(500, 1)
            return

        # Find matching stops
        results = self.search_stops(search_text)

        
        self.current_search_results = results[:4]

        self.stop_results.set_size(
            500,
            max(1, len(self.current_search_results)) * 38
        )

        for i, stop in enumerate(self.current_search_results):
            button = lv.button(self.stop_results)
            button.set_size(480, 35)
            button.align(lv.ALIGN.TOP_LEFT, 0, i * 38)

            label = lv.label(button)
            label.set_text(stop["name"])
            label.center()

            button.add_event_cb(
                self.on_stop_result_clicked,
                lv.EVENT.CLICKED,
                None
            )

    def on_stop_result_clicked(self, event):
        button = event.get_target_obj()
        label = button.get_child(0)
        stop_name = label.get_text()

        for stop in self.current_search_results:
            if stop["name"] == stop_name:
                self.select_stop(stop)
                break

        self.selected_stop_label.set_text(
            "Selected stop: " + self.selected_stop_name
        )

        self.keyboard.add_flag(lv.obj.FLAG.HIDDEN)
        self.keyboard.set_textarea(None)

        self.stop_results.clean()
        self.stop_results.set_size(500, 1)
        self.stop_search.set_text("")
    
    def select_stop(self, stop):
        self.selected_stop_id = stop["id"]
        self.selected_stop_name = stop["name"]

        log("Selected stop: %s" % self.selected_stop_name)

        self.update_departures()


    def create_ui(self):
        'Function: Creates UI'
        self.tileview = lv.tileview(lv.screen_active())
        self.tileview.set_size(600, 450)
        self.tileview.set_scrollbar_mode(lv.SCROLLBAR_MODE.OFF)

        self.tile1 = self.tileview.add_tile(0, 0, lv.DIR.RIGHT)
        self.tile2 = self.tileview.add_tile(1, 0, lv.DIR.LEFT | lv.DIR.RIGHT)
        self.tile3 = self.tileview.add_tile(2, 0, lv.DIR.LEFT)

        """ Tile 1 """
        
        # Titel
        self.tile1_label = lv.label(self.tile1)
        self.tile1_label.set_text("Public Transport")
        self.tile1_label.set_style_text_font(lv.font_montserrat_28, 0)
        self.tile1_label.center()
        with open ("settings.txt","r") as s:
            s.readline()
            dark = True
            if (s.readline().strip() == "Light"):
                dark = False
            apply_tile_colors(self.tile1, dark)

        
        #Grupp Nummer
        self.group_number = lv.label(self.tile1)
        self.group_number.set_text("Group 20")
        self.group_number.set_style_text_font(lv.font_montserrat_14, 0)
        self.group_number.align(lv.ALIGN.TOP_LEFT, 10, 10)
        # self.group_number.set_style_text_color(lv.color_hex(0x000000), 0)
            
        #Version
        self.version_label = lv.label(self.tile1)
        self.version_label.set_text("Version: 1.5")
        self.version_label.set_style_text_font(lv.font_montserrat_14, 0)
        self.version_label.align(lv.ALIGN.BOTTOM_LEFT, 10, -10)
        # self.version_label.set_style_text_color(lv.color_hex(0x000000), 0)
        
        #Gruppmedlemmar
        self.members_label = lv.label(self.tile1)
        self.members_label.set_text("Lucas, Matheo, William, Alex, Sam")
        self.members_label.set_style_text_font(lv.font_montserrat_14, 0)
        self.members_label.align(lv.ALIGN.TOP_RIGHT, -10, 10)
        # self.members_label.set_style_text_color(lv.color_hex(0x000000), 0)
        
        """ Tile 2 """
        
        self.tile2_label = lv.label(self.tile2)
        self.tile2_label.set_text("Departures")
        self.tile2_label.set_style_text_font(lv.font_montserrat_28, 0)
        self.tile2_label.align(lv.ALIGN.TOP_MID, 0, 10)

        # Refresh: Button
        self.refresh_button = lv.button(self.tile2)
        self.refresh_button.align(lv.ALIGN.BOTTOM_LEFT, 10, -10)
        self.refresh_button.set_size(100, 30)
        self.refresh_button.add_event_cb(self.on_refresh, lv.EVENT.CLICKED, None)

        # Refresh: Label
        self.refresh_button_l = lv.label(self.refresh_button)
        self.refresh_button_l.set_text("Refresh")
        self.refresh_button_l.set_style_text_font(lv.font_montserrat_14, 0)

        # Departures table
        self.table = lv.table(self.tile2)
        self.table.set_row_count(5)
        self.table.set_column_count(5)
        self.table.set_size(500, 300)
        self.table.align(lv.ALIGN.TOP_MID, 0, 115)

        for i in range(5):
            self.table.set_column_width(i, 100)

        self.table.set_cell_value(0, 0, "Time:")
        self.table.set_cell_value(0, 1, "Line:")
        self.table.set_cell_value(0, 2, "Dest.:")
        self.table.set_cell_value(0, 3, "Status:")
        self.table.set_cell_value(0, 4, "Tran.:")

        # Selected stop
        self.selected_stop_label = lv.label(self.tile2)
        self.selected_stop_label.set_text(
            "Selected stop: " + self.selected_stop_name
        )
        self.selected_stop_label.align(lv.ALIGN.TOP_LEFT, 10, 45)

        # Search field
        self.stop_search = lv.textarea(self.tile2)
        self.stop_search.set_one_line(True)
        self.stop_search.set_placeholder_text("Search for a stop...")
        self.stop_search.set_size(500, 35)
        self.stop_search.align(lv.ALIGN.TOP_MID, 0, 70)
        self.stop_search.add_event_cb(
            self.on_stop_search,
            lv.EVENT.VALUE_CHANGED,
            None
        )

        # Search results
        self.stop_results = lv.obj(self.tile2)
        self.stop_results.set_size(500, 1)
        self.stop_results.align(lv.ALIGN.TOP_MID, 0, 110)
       


        # Virtual keyboard
        self.keyboard = lv.keyboard(self.tile2)
        self.keyboard.set_size(600, 180)
        self.keyboard.align(lv.ALIGN.BOTTOM_MID, 0, 0)
        self.keyboard.set_textarea(self.stop_search)
        self.keyboard.add_flag(lv.obj.FLAG.HIDDEN)

        # Show keyboard when search field is focused
        self.stop_search.add_event_cb(
            self.on_stop_search_focus,
            lv.EVENT.CLICKED,
            None
        )

        # Hide keyboard when OK or Cancel is pressed
        self.keyboard.add_event_cb(
            self.on_keyboard_event,
            lv.EVENT.READY,
            None
        )
        self.keyboard.add_event_cb(
            self.on_keyboard_event,
            lv.EVENT.CANCEL,
            None
        )


    



        """ Tile 3 """

        #Titel
        self.tile3_label = lv.label(self.tile3)
        self.tile3_label.set_text("Settings:")
        self.tile3_label.set_style_text_font(lv.font_montserrat_28, 0)
        self.tile3_label.align(lv.ALIGN.TOP_LEFT, 235, 30)
        with open ("settings.txt","r") as s:
            s.readline()
            dark = True
            if (s.readline().strip() == "Light"):
                dark = False
            apply_tile_colors(self.tile3, dark)
        
        # Transport Typ: Label
        self.transport_type_l = lv.label(self.tile3)
        self.transport_type_l.set_text("Transport Type:")
        self.transport_type_l.set_style_text_font(lv.font_montserrat_14, 0)
        self.transport_type_l.align(lv.ALIGN.TOP_LEFT, 60, 120)
        
        # Transport Typ: Dropdown
        self.transport_type = lv.dropdown(self.tile3)
        self.transport_type.set_options("All\nBus\nTrain\nFerry")
        self.transport_type.set_style_text_font(lv.font_montserrat_14, 0)
        self.transport_type.align(lv.ALIGN.TOP_LEFT, 55, 140)

        # Activates whenever the selected option changes
        self.transport_type.add_event_cb(self.on_change_transport_type, lv.EVENT.VALUE_CHANGED, None)

        # Makes sure the dropdown starts with the default setting as its "selected" option
        with open("settings.txt", "r") as s:
            self.transport_type.set_selected(self.transport_type.get_option_index(s.readline().strip()))
        
        # Color Scheme: Label
        self.color_scheme_l = lv.label(self.tile3)
        self.color_scheme_l.set_text("Color Scheme:")
        self.color_scheme_l.set_style_text_font(lv.font_montserrat_14, 0)
        self.color_scheme_l.align(lv.ALIGN.TOP_RIGHT, -60, 120)
                
        # Color Scheme: Dropdown
        self.color_scheme = lv.dropdown(self.tile3)
        self.color_scheme.set_options("Light\nDark")
        self.color_scheme.set_style_text_font(lv.font_montserrat_14, 0)
        self.color_scheme.align(lv.ALIGN.TOP_RIGHT, -55, 140)

        # Makes sure the dropdown starts with the default setting as its "selected" option
        with open("settings.txt", "r") as s:
            s.readline() # Color scheme setting is on the second like, so we burn a "readline" to get there
            self.color_scheme.set_selected(self.color_scheme.get_option_index(s.readline().strip()))

        # Activates/deactivates dark mode
        self.color_scheme.add_event_cb(self.on_change_color_scheme, lv.EVENT.VALUE_CHANGED, None)

        # Wifi Check: Button
        self.wifi_check = lv.button(self.tile3)
        self.wifi_check.align(lv.ALIGN.BOTTOM_LEFT, 10, -10)
        self.wifi_check.set_size(135, 30)
        self.wifi_check.add_event_cb(self.on_check_wifi, lv.EVENT.CLICKED, None)

        # Wifi Check: Label
        self.wifi_check_l = lv.label(self.wifi_check)
        self.wifi_check_l.set_text("Check WiFi")
        self.wifi_check_l.set_style_text_font(lv.font_montserrat_14, 0)

        # Reset button
        self.reset = lv.button(self.tile3)
        self.reset.align(lv.ALIGN.BOTTOM_RIGHT, 0, 0)
        self.reset_label = lv.label(self.reset)
        self.reset_label.set_text("Reset")
        self.reset.add_event_cb(self.reset_clicked, lv.EVENT.CLICKED, None)

        # Save button
        self.save = lv.button(self.tile3)
        self.save.align(lv.ALIGN.BOTTOM_MID, 0, 0)
        self.save_label = lv.label(self.save)
        self.save_label.set_text("Save")
        self.save.add_event_cb(self.save_default_settings, lv.EVENT.CLICKED, None)


    def reset_clicked(self, _event):
        with open("settings.txt", "r") as s:
            self.transport_type.set_selected(self.transport_type.get_option_index(s.readline().strip()))
            self.color_scheme.set_selected(self.color_scheme.get_option_index(s.readline().strip()))
        self.on_change_color_scheme(None)
        self.update_departures()

    def on_refresh(self, _event):
        self.update_departures()


    def update_departures(self, update=None):

        # Check that a stop has been selected
        if self.selected_stop_id is None:
            log("No stop selected")
            return

        # Check Wi-Fi connection
        if self.wifi.wifi_conection() is True:
            try:
                # Get selected transport type
                selected_transport = [
                    "ALL", "BUS", "TRAIN", "FERRY"
                ][self.transport_type.get_selected()]

                # Get formatted departures from Trafiklab
                departures = get_filtered_departures(
                    self.selected_stop_id,
                    selected_transport
                )

                # Clear old departures
                for row in range(1, 5):
                    for column in range(5):
                        self.table.set_cell_value(row, column, "")

                # Display new departures
                for row, departure in enumerate(departures[:4]):
                    self.table.set_cell_value(row + 1, 0, departure["time"])
                    self.table.set_cell_value(row + 1, 1, departure["line"])
                    self.table.set_cell_value(row + 1, 2, departure["destination"])
                    self.table.set_cell_value(row + 1, 3, departure["status"])
                    self.table.set_cell_value(row + 1, 4, departure["transport_type"])

            except Exception as error:
                log("Can not get departures: %r" % (error,))

    def on_check_wifi(self, _event):
        if (self.wifi.wifi_conection() == True):
            self.wifi_check_l.set_text("Connected")
        else:
            self.wifi_check_l.set_text("Not Connected")

    def on_change_color_scheme(self, _event):
        dark = True
        if (self.color_scheme.get_selected() == 0):
            dark = False

        apply_tile_colors(self.tile1, dark)
        apply_tile_colors(self.tile2, dark)
        apply_tile_colors(self.tile3, dark)

    def on_change_transport_type(self, _event):
        self.update_departures()

    def save_default_settings(self, _event):

        transport_types = ["All", "Bus", "Train", "Ferry"]
        color_schemes = ["Light", "Dark"]
        with open("settings.txt", "w") as s:
            s.write(f"{transport_types[self.transport_type.get_selected()]}\n{color_schemes[self.color_scheme.get_selected()]}\n")


try:
    app = Application()
except Exception as error:
    log("FATAL: %r" % (error,))
    sys.print_exception(error)
    raise

## Introduction
<<<<<<< HEAD

This program is designed to give general traffic information for different transport types in the Karlskrona area. It solvs problem with opening an app or a website for seeing the departures data. Using the Trafiklab Realtime API on an ESP32 Microcontroller. It shows us a departures screen from different stops. It also utilizes PlatformIO to send the project to the device and help it run.

### Getting started

Clone github repository to VScode. Create a new file secrets.py with WiFi name and passward, in addition add API key.

WIFI_SSID = ""
WIFI_PASSWORD = ""
TRAFIKLAB_API_KEY = ""

Do not push this file to github.
=======
This program is designed to give general traffic information for different transport types in the Karlskrona area using the Trafiklab Realtime API on an ESP32 display. It also utilizes PlatformIO to send the project to the device and help it run.
>>>>>>> 821bbd93e6f44be10a555bb8fe8cfa7828afc002

### Dependencies
This project is dependent on PlatformIO to run ([https://platformio.org/]). It can be downloaded as an extention on VSCode's marketplace for free. Once downloaded, you may need to manually direct it to the main overarching folder of the program before it can function.

It's also exclusively meant to run on an ESP32 display. How to set up the device for running the program is detailed in the below section.

## Building and running
First, make sure the device is able to connect to the internet:
- Open the **"secrets_example.py"** file. (Note: It should really be **"secrets.py"** but that doesn't work for an unknown reason)
- Input the SSID and password of your wifi for the variables *WIFI_SSID* and *WIFI_PASSWORD* respectfully.
- Input the API key (cda6c427fcc5429695acc6f9e46d08eb) into the *TRAFIKLAB_API_KEY* variable.

Then, plug in the ESP32 display to the computer. Next, make sure it isnt currently active. This is done by holding down the left side of the big reset button at the bottom of the display while at the same time pressing the right side of said button. When this is performed successfully the screen should go fully dark whilst the red light at the bottom remains on and blinking. Then, save your project and select **"PlatformIO"** in the menu on the left. It should open up a screen with a bunch of folders like this. Next, click the **"Deploy complete project"** button within the **"Custom"** folder. In the terminal it should show the progress of your upload. Wait until you see "Success" in green text and then press the right side of the reset button to turn on the display again. It should display a black screen for a few seconds before loading up the program. If it takes much longer (15 seconds), that means the Wi-Fi didnt properly connect to the device.

<<<<<<< HEAD
The startupprocedure: the walcome page is the first thing you will see. Swipe left to departures screen, there you can search after different departures stopps. You can also see a refresh button to refrash the departures screen or wait for 60 secods and it will updates itself. By swiping left one more time you can see the settings page where you can choose Dark or Light mode and different transportations type and make them default.

Program can not take arguments or modes, all settings configurations is made on the third page.

## Features

- [x] **US1.1:** As a user, I want to see a starting screen displaying the project name, current program version, group number, and members' names.
- [x] **US1.2B:** As a user, I want to see the departure screen showing departure data: departure time, line, destination, and departure status for any destinations in Karlskrona using live data from Trafiklab (https://www.trafiklab.se/sv/api/our-apis/trafiklab-realtime-apis/). Tile
- [x] **US2.1:** As a user, I want to navigate between different screens by sliding a finger over the touchscreen.
- [x] **US3.1:** As a user, I want to access a settings screen.
- [x] **US3.2C:** As a user, I want to search and select different stops for US1.2B.
- [x] **US3.3:** As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown.
- [x] **US3.4:** As a user, I want to save my current settings as the default and have them restored when the device restarts.
- [x] **US3.5:** As a user, I want to reset my current settings to the stored default settings.
- [x] **US4.1:** As a user, I want the live departure data to update automatically in 60 seconds.
- [x] **US4.2B:** As a user, I want to manually refresh the departure data with a button in the settings screen.
- [x] **US4.3:** As a user, I want to see the current Wi-Fi connection and live data status on the settings screen.
- [ ] **US5.1:** As a user, I want to access a journey selection screen.
- [ ] **US5.2B:** As a user, I want to search for and select a starting stop and a final destination stop for US5.3.
- [ ] **US5.3B:** As a user, I want to see the top matching journey, based on arrival time to the final destination, that shows the departure time for each intermediate stop where I must change transportation.
=======
Finally, if you want to make changes to the program files and then run the program again after having already ran **"Deploy complete project"**, select **"Flash Python application"** instead to speed up the process.

## Features
[X] **US1.1:** As a user, I want to see a starting screen displaying the project name, current program version, group number, and members' names.
[X] **US1.2B:** As a user, I want to see the departure screen showing departure data: departure time, line, destination, and departure status for any destinations in Karlskrona using live data from Trafiklab (https://www.trafiklab.se/sv/api/our-apis/trafiklab-realtime-apis/). Tile 
[X] **US2.1:** As a user, I want to navigate between different screens by sliding a finger over the touchscreen.
[X] **US3.1:** As a user, I want to access a settings screen.
[X] **US3.2C:** As a user, I want to search and select different stops for US1.2B.
[X] **US3.3:** As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown.
[X] **US3.4:** As a user, I want to save my current settings as the default and have them restored when the device restarts.
[X] **US3.5:** As a user, I want to reset my current settings to the stored default settings.
[X] **US4.1:** As a user, I want the live departure data to update automatically in 60 seconds.
[X] **US4.2B:** As a user, I want to manually refresh the departure data with a button in the settings screen.
[X] **US4.3:** As a user, I want to see the current Wi-Fi connection and live data status on the settings screen.
[ ] **US5.1:** As a user, I want to access a journey selection screen.
[ ] **US5.2B:** As a user, I want to search for and select a starting stop and a final destination stop for US5.3.
[ ] **US5.3B:** As a user, I want to see the top matching journey, based on arrival time to the final destination, that shows the departure time for each intermediate stop where I must change transportation.
>>>>>>> 821bbd93e6f44be10a555bb8fe8cfa7828afc002

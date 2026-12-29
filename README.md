# Deltapadv2
[![View PCB on KiCanvas](https://hack.club/pcb-badge)](https://kicanvas.org/?repo=https://github.com/bhuvan-rai/Deltapadv2/blob/main/PCB/deltapadv2.kicad_pcb)

Deltapadv2 is the *FULLY Revamped/Remade and Improved version , all from scratch*, of the incomplete and broken [deltapad](https://github.com/bhuvan-rai/Deltapad)

![Assembledcase](./Assets/Model(viewed%20from%20right).png)

This is my own *BACKLIT 6 key Macropad* with an OLED Display , it uses SEEED Xiao RP2040 as the microprocessor.

EVERYTHING was made custom by me , from the pcb , to the cad , to the firmware _(Very proud of the hardware)_

## Features:

- custom 3D printed CAD case with a top and bottom , secured with heat set inserts + screw!!
- 0.91in OLED Display for cool purposes (the pin order is GND-VCC-SCL-SDA, MAKE SURE YOUR PCB MATCHES)
- SK6812 MINI-E LEDs for cool BACKLIT effect under the switches
- Black Cherry Mx-style Keys , linear cuz satisfying

## CAD Model:

Everything fits together using 4 M3X4 heat set inserts and 4 M3X16 screws
It has 2 separate pieces , TOP and BOTTOM .

| Assembled Case | Top + Bottom |
|---| --- |
|![Assembled Case image](./Assets/ASSEMBLED%20CASE.png) |![TOP+BOTTOM image](./Assets/Case%20TOP+BOTTOM.png)|

i'm giving ALL Screw and Heat-set insert data i found and used just incase anyone wants to replicate my build accurately:

| | DATA | Screw | Heat-set Insert |
| -------------| ------------- | ------------- | ------------- |
| 1 | **Material** | Steel | Brass |
| 2 | **ISO** | M3X16 | M3X4 |
| 3 | **Depth** | 16mm | 4mm |
| 4 | **Outer Diameter ( Width )** | 3mm | 5mm (TOP , use this) which tends to 4mm (BOTTOM) |
| 5 | **Inner Diameter ( hole/thread )** | | 3mm |
| 6 | **Head Height** | 1.65mm | |
| 7 | **Head Diameter/Width**| 5.7mm | |
| 8 | **Screw Cap** | Button Head Socket , Needs 2.0mm Allen Key | |
( personally took me a ton of time to research all data for my cad )

## Schematic:

![Schematic image](./Assets/SCHEMATIC.png)

## PCB:
![PCB front image](./Assets/PCB.png)
I used MX_Cherry for the keyswitch footprints
( i love honey bee from Bee swarm simulator )
## Firmware Overview:
This hackpad uses KMK firmware for everything , so CircuitPython is needed

- 2 out of 6 keys currently act as shortcuts , the 3rd one opens my github page !!
- Will add the OLED display later , so i removed the useless display modules
- Cool Backlit control u can manage on the firmware easily , brightness and colour!

I might add more in the future to OLED and the last 3 keys ! That's it for now
## BOM:
**QUICK summary : 1 build net cost : ~$39.86**
### --Required Components--

|| Component | Qty per build | Best local link| Price / Qty | Ordered Qty | Total cost( + GST) |  |
|-----------------|----------------------|---------------|------------------|-------------|----------------|------------|---|
| 1 | TH 1N4148 Diodes | 6 | [Robu.in page](https://robu.in/product/1n4148-t50a-onsemi-100v-1v10ma-4ns-200ma-do-35-switching-diodes-rohs/) | ₹ 3.37 / 1  | 12 | ₹ 38.52||
| 2 | SK6812 MINI-E LEDs | 6 | [digikey.in page](https://www.digikey.in/en/products/detail/adafruit-industries-llc/4960/14302512)| ₹ 276 / 10  | 20 | ₹ 552.00||
| 3 | DSA Black white keycaps | 6 | [neomacro.in page](https://neomacro.in/products/dsa-blank-keycaps)| ₹ 3.37 / 10 | 10 | ₹ 200.60 ||
| 4 | MX Cherry keyboard switches | 6 | [neomacro.in page](https://neomacro.in/products/cherry-mx-switches)| ₹ 335 / 10 | 10 | ₹ 395.30||
| 5 | Seeed Xiao RP2040| 1 | [Thinkrobotics.com page](https://thinkrobotics.com/products/seeed-studio-xiao-rp2040) | ₹ 549 / 1 | 1 | ₹ 647.00 ||
| 6 | 0.91inch OLED screen| 1 | [techdelivers.com page](https://techdelivers.com/0-91-inch-oled-lcd-display-module-blue-128x32-i2c-iic-serial)| ₹ 169 / 1   | 2 | ₹ 398.80 ||
|  ||||| Net Component Cost | $24.26 |
|  ||||| NET COST 1 BUILD ( +PCB cost , $15)| $39.26 |


### --JLCPCB PCB Production--
*Minimum order quantity is 5 for both , i prefer lioncircuits cuz cheaper and local*
| Method | Production Cost | Shipping | Estimated India Customs | Net Cost |
| ------------- | --------------- | --------------- | --------------- | --------------- |
| JLCPCB  | ~$3.2 | $9.2 | ~$6.5-7.6 | ~$18.9-$20|
| India , lioncircuits  | $14.8 | $0 | $0 |$14.8 |
JLCPCB:
![JLCPCB cost image](./Assets/PCBcost.png)
lioncircuits ( which is cheaper for me ) :
![LIONCIRCUITS cost image](./Assets/LocalPCBcost.png)

[PCB Production folder ( includes gerbers ) ](./Production/)

## DEVLOGS/JOURNAL

[Click here to access ALL my devlogs/journals to see how i made this](./JOURNAL.md)

## EXTRA

AI Disclosure:
During this project, I used AI to 
- help with debugging schematic electrical errors , which helped me understand the usage of PWR_FLAGS as an important power symbol to add alongside gnd and power inputs . 
- Understand heat-set insert placement , and figure out how to places holes in FUSION360 with valid ISO type , aswell as how to place vias in KiCad while routing

pretty proud of this project , aswell as this readme .... took me a whole evening to write and organise all stuff oh my days
im so glad i was able to make this regardless of all the problems i faced in my way
god bless , peace !

# Deltapadv2

Deltapadv2 is the *FULLY Revamped/Remade and Improved version , all from scratch*, of [deltapad](https://github.com/bhuvan-rai/Deltapad)

![Assembledcase](./Assets/Model(viewed%20from%20right).png)

This is my own *BACKLIT 6 key Macropad* with an OLED Display , it uses SEEED Xiao RP2040 as the microprocessor.

EVERYTHING was made custom by me , from the pcb , to the cad , to the firmware _(Very proud of the hardware)_

## Features:

- custom 3D printed CAD case with a top and bottom , secured with heat set inserts + screw!!
- 128x32 OLED Display for cool purposes
- SK6812 MINI-E LED for cool BACKLIT effect under the switches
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
This hackpad uses KMK firmware for everything , hence CircuitPython is needed.

- 3 out of 6 keys currently act as shortcuts ( 2 key shortcuts , 1 link ( my github lol ) ) .
- Will tune the OLED display later
- Backlit control using variables ( brightness / control )
I might add more in the future! That's it for now
## BOM:
**QUICK summary : 1 build net cost : ~$41.2**
### --Required Components--

| ****  | **Component**| **Qty per build** | **Best local links**| **PricePER Unit ( INR )** | **Minumum Orderable quantity (MOQ)** | **Ordered Qty** | **Shipping** | **Total cost ( INR )** |
|-------|--------|------|----------|--------------|-----------|----|-----------|-----------|
| 1     | TH 1N4148 Diodes            | 6                 | [amazon.in page](https://www.amazon.in/gp/product/B0HTQFVHF1/ref=ox_sc_act_title_3?smid=A2CH1K87VKYXU8&psc=1) | ₹ 5.90                    | 10.00                                | 10.00           | ₹ 0.00       | ₹ 59.00                |
| 2     | SK6812 MINI-E LEDs          | 6                 | [amazon.in page](https://www.amazon.in/gp/product/B0H7C6SDCG/ref=ox_sc_act_title_4?smid=A2YFKM42Q0HTNB&psc=1) | ₹ 79.70                   | 3.00                                 | 6.00            | ₹ 0.00       | ₹ 479.00               |
| 3     | DSA Black white keycaps     | 6                 | [neomacro.in page](https://neomacro.in/products/dsa-blank-keycaps)                                              | ₹ 17.00                   | 10.00                                | 10.00           | ₹ 30.60      | ₹ 170.00               |
| 4     | MX Cherry keyboard switches | 6                 | [neomacro.in page](https://neomacro.in/products/cherry-mx-switches)                                             | ₹ 33.50                   | 10.00                                | 10.00           | ₹ 60.30      | ₹ 335.00               |
| 5     | Seeed Xiao RP2040           | 1                 | [amazon.in page](https://www.amazon.in/gp/product/B0FVF1V3P4/ref=ox_sc_act_title_2?smid=AJ6SIZC8YQDZX&th=1)   | ₹ 999.00                  | 1.00                                 | 1.00            | ₹ 0.00       | ₹ 999.00               |
| 6     | 0.91inch OLED screen        | 1                 | [amazon.in page](https://www.amazon.in/gp/product/B0H595JTK9/ref=ox_sc_act_title_1?smid=A1EI3W38363ORB&psc=1) | ₹ 249.00                  | 1.00                                 | 1.00            | ₹ 0.00       | ₹ 249.00               |
| 7     | PCB                         | 1                 | [lioncircuits home page](https://www.lioncircuits.com)                                                                | ₹ 244.00                  | 5.00                                 | 5.00            | ₹ 280.00     | ₹ 1,500.00             |
| Total |||||||| ₹ 3,791.00 |

### --EXTRA: PCB Production--
*Minimum order quantity is 5 for both , i prefer lioncircuits cuz cheaper and local*
| Method | Production Cost | Shipping | Estimated India Customs | Net Cost |
| ------------- | -- | -- | -- | -- |
| JLCPCB  | ~$3.2 | $9.2 | ~$6.5-7.6 + extra charges | ~$20+ |
| India , lioncircuits  | $16 | $0 | $0 | $16 |
JLCPCB:
![JLCPCB cost image](./Assets/PCBcost.png)
lioncircuits ( which is cheaper for me ) :
![LIONCIRCUITS cost image](./Assets/LocalPCBcost.png)

[PCB Production folder ( includes gerbers ) ](./Production/)

## DEVLOGS/JOURNAL

[Click here to access ALL my devlogs/journals to see how i made this](./JOURNAL.md)

## EXTRA

pretty proud of this project , aswell as this readme .... took me a whole evening to write and organise all stuff oh my days
im so glad i was able to make this regardless of all the problems i faced in my way
god bless , peace !

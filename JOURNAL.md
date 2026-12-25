---
title: "Deltapadv2"
github: "https://github.com/bhuvan-rai/Deltapadv2"
description: "A fully revamped from scratch version 2 of my old , unfinished deltapad v1 .\nA custom macropad/hackpad inspired off deltarune (initially)"
created_at: "2026-12-23"
total_time: "5h 30m"
---

# December 24, 2026: PCB completed fully routed with custom additions , base done
<!-- fabricate:entry 7548 -->

## My first devlog on fabricate for **Deltapad V2!!**( 24/12/2026 ) ,
TOTAL revamp of my old incomplete custom macropad  
_Here is all i did , in order:_
1) Reconfigured the schematic of **V1** , organized it cause it had a ton of errors
2) **Created the PCB** , but this time i decided to minimize the pcb as much as possible , hence i kept it to **70mmx70mm** . The pcb contains :
- 6 cherry mx ( inspired ) switches 
- 1 SK6812MINI E-LED ( i decided to keep an e-led just to check power status lol )
- 1 0.91inch OLED display
- 1 Seeed Xiao RP2040 
- 6 diodes

_i decided to add the .step files to each component aswell because it gave a way better 3d render result and would lower my work during case building_

3) **started with the case model** : made a very very basic case with no holes or openings . Will focus on getting the openings in , still need to figure out which keyboard layout i should choose from [this](https://www.monsgeek.com/blog/comprehensive-guide-to-keyboard-mounting-styles/)

Most if not all of my next hours would go into getting a Minimum viable case which is functional , then improvements over it . 
Peace !

![](https://fabricate.hackclub-assets.com/f747c6beb32173d80809468670ec9e0bff65efe6c2d1b774b9b6b8fb06b11977/image-png/Screenshot%202026-12-22%20201910.png)
![](https://fabricate.hackclub-assets.com/5d0e35ac144544cfc991d67fe2554373484a83cf46517018f36112a58b95bde2/image-png/Screenshot%202026-12-20%20204013.png)

Timelapse: https://lapse.hackclub.com/timelapse/EbrSn1RsRmtz
Timelapse: https://lapse.hackclub.com/timelapse/cB05Z1RV7Ny2

**Total time spent: 4h**

# December 26, 2026: Schematic and PCB revamp + Cad base refined !!
<!-- fabricate:entry 7802 -->

## _Well......_
I was going to complete most of the CAD today but like i found a REALLY REALLY interesting inspiration for a backlit hackpad , [here is the github repo , it is called stratum](https://github.com/amperolithic/stratum-macropad)

So i changed my *schematic* from 1 SK6812 MINI E-LED to 6 , each for one of my switches , in hopes to replicate the backlit effect .
i noticed while making the case that the *diodes and OLED were clipping with the top part of the case* , so i voluntarily decided to shift the diodes under the OLED , and i will most probably keep that zone open unless i think of a better idea
Re-routing the PCB was a pain because of so much components in such a small space , i had to learn how to use *vias* , and vias i did , alot and i mean alot of vias exist in my pcb , but its all routed nicely so its all good at the end . I also learnt about PWR_FLAGS in kicad schematics to signify power entry 
The pcb NOW contains :

- 6 cherry mx ( inspired ) switches
- 6 SK6812MINI E-LED ( i decided to keep an e-led just to check power status lol )
- 1 0.91inch OLED display
- 1 Seeed Xiao RP2040
- 6 diodes

Well , CAD is next again ( Sandwich layout )
Peace !

![](https://fabricate.hackclub-assets.com/1711ec90cb2e4a4fa643eb01080326672451b92cef48fee0e9745820c3921230/image-png/Screenshot%202026-12-26%20014632.png)
![](https://fabricate.hackclub-assets.com/bc1aca43eefc5c637ce191260010d0b43ce7764971e7e501a9f1c62ea5297416/image-png/Screenshot%202026-12-26%20014643.png)
![](https://fabricate.hackclub-assets.com/4f846380fb19d23b7a79a51636190a3243902c4de4f12be13de7ad000b59551d/image-png/Screenshot%202026-12-26%20014655.png)
![](https://fabricate.hackclub-assets.com/a1353ae2e9674fa7491ff105ebbf8c3325d8a740e1e6319fb74f230e95b0a9e0/image-png/Screenshot%202026-12-26%20014815.png)

Timelapse: https://lapse.hackclub.com/timelapse/D5qF4SfZKys_
Timelapse: https://lapse.hackclub.com/timelapse/_zbB_9etw-zp

**Total time spent: 1h 30m**

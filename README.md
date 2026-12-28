WIP ( currently a copy of journal.md )
---
title: "Deltapadv2"
github: "https://github.com/bhuvan-rai/Deltapadv2"
description: "A fully revamped from scratch version 2 of my old , unfinished deltapad v1 .\nA custom macropad/hackpad inspired off deltarune (initially)"
created_at: "2026-12-23"
total_time: "7h 48m"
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

# December 28, 2026: 3D CAD model Completed , hardware stuff is done!!
<!-- fabricate:entry 8319 -->

## Considering only my CAD stuff was left , i went full force into making the CAD model !!

- experimented with **appearances and modify edge settings** to give a nice cool look to the model
- fixed all layout issues , especially the Diode and Oled zone . For that , i decided to add a grid like pattern on the 3d model above the diodes !! ( it looks cool )
- added 3d model of keys over switches , aswell as the **new REVAMPED PCB**'s 3d model from previous Devlog , replacing the old one .
- experimented with screws , lengths .... took me a LOT of time to research the dimensions of screws i would be using 
_( cause i don't have a caliper , a plastic scale can only get you so far )_
but at the end of the day , i was able to add perfect holes to my design.

i hate how FUSION does not allow you to add heat set insert 3D models on free plan , now my screws are technically floating but its not like the screws will be 3d printed lol .

I learnt about how to use the heat set inserts and its safe to say , they are really useful . i have 5mm OD heat set inserts , so i decided to go with a 4mm hole ( the screws aren't 5mm fully , they tend to go from 5 to 4mm , which is the OD of its bottom )

i also decided to format my project folder and github to be better for _ship-purposes_

~well , regardless of it all , My **CAD + PCB** are ready !!!  
This concludes the HARDWARE part . the only thing left is a nice BOM , cost of production , README and firmware .

Thank you for reading this , 
Peace!

![](https://fabricate.hackclub-assets.com/7454baff06f876b0d563f255fd1843e6c252adffc18cee778f18d49e0bb950a4/image-png/ASSEMBLED%20CASE.png)
![](https://fabricate.hackclub-assets.com/3cd69361195ec02fccb3dc54928844bef0115bebab438ebf37ad8e32358872cc/image-png/Case%20TOP%2BBOTTOM.png)
![](https://fabricate.hackclub-assets.com/3b73e749c133ffc2a30efe71f7cfa09023e80b8a1ffe37360feef74ee5c10c9e/image-jpeg/WhatsApp%20Image%202026-12-28%20at%2023.31.24%20%281%29.jpeg)

Timelapse: https://lapse.hackclub.com/timelapse/qB6nnqlFhOJP
Timelapse: https://lapse.hackclub.com/timelapse/HGtiCz423SwY

**Total time spent: 2h 18m**

---
title: "Deltapadv2"
github: "https://github.com/bhuvan-rai/Deltapadv2"
description: "A fully revamped from scratch version 2 of my old , unfinished deltapad v1 .\nA custom macropad/hackpad inspired off deltarune (initially)"
created_at: "2026-12-23"
total_time: "8h 48m"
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

# December 30, 2026: Researched for BOM , Completed README , fixes
<!-- fabricate:entry 8447 -->

## I was finally able to get my build ready!
Today i spent my whole day into fixing the lingering issues in my cad , then organizing my folders , then making my BOM with a ton of research , AND finally writing readme... Most of my time of today went into hackatime on vscode as compared Lapse as i mostly did typing stuff than hardware

It was a really painful process  
- I had to rewrite the BOM thrice , because i kept finding issues and more cost-effective options . I think the BOM as of right now is pretty decent , i tried to source cheaper but the sites looked shady and the SEEED xiao rp2040's especially looked off . I found it on Digikey but they were adding Rs1,200 onto the MRP cuz of international shipping , so i sourced it from amazon .

- The SK6812 mini e-leds were also a problem for me . 99% of Websites don't retail them in single or small batches , most were in batches of 50-100 ( and of course , i don't need 50 or 100 ) . I found the best deal on AMAZON , 3 pieces per purchase , so i will buy 2 ( since i need 6 eleds ONLY )

- I found an insane site for the Key switches and the caps , no issues over there . Oled site is also amazon 
( I prefer amazon as they 100% accept international cards , and free delivery 99% of the time)

- Diodes were easy aswell on amazon , i just used the unique number ( 1N4148 ) and found them easily 

- For pcb , both **JLCPCB** and the suggested **SEEED xiao fusion smthing pcb service** were wayy too expensive as compared to a local option in india called [LIONCIRCUITS](https://www.lioncircuits.com) , which seem pretty trustable . The lowest quote i could find for the pcb was $16 , which is lower than JLCPCB's net of **$20+ ( after customs )** . I did not even DARE to check SEEED fusion service cause the shipping alone was **$20+** to INDIA.
All sites were showing 5 as minimum order quantity sadly . [Here is the BOM csv](https://github.com/bhuvan-rai/Deltapadv2/blob/main/bom.csv) .

**.. ANYWAYS !!!** everything is done , i am ready for a design review submission . Pretty proud of what Deltapadv2 has became .

I DID face obstacles while making Deltapadv2 , maybe even more than OG broken Deltapad in july , but it is wayy more functional and useable now that i learnt how to use _FUSION and KiCad_, and its safe to say , this is my BEST hardware project yet , and i would love to build it.
__"All my victories belong to God, and all my losses are mine alone"__ ( i wanted to end this journal with a cool quote )
god bless , peace !

![](https://fabricate.hackclub-assets.com/04af4f66054675c698f4eb3d36bd24680faf02b69432e01f4607886a83f50d19/image-png/Model%28viewed%20from%20right%29.png)
![](https://fabricate.hackclub-assets.com/8d989a288b012133bd4469968feeb890b176532ffcd2146edb52c5ae4076ee04/image-jpeg/WhatsApp%20Image%202026-12-30%20at%2000.08.47.jpeg)
![](https://fabricate.hackclub-assets.com/547d67a3321f45b763a0134a7457f96d5dd45b4807a556394e8d038d78acf498/image-png/Screenshot%202026-12-30%20192719.png)
![](https://fabricate.hackclub-assets.com/b4de4b16b37c081a230fd4a8f733bd11794cfa6f5ff822377a3c5932f1d045c7/image-png/Screenshot%202026-12-30%20172003.png)
![](https://fabricate.hackclub-assets.com/900c0df98d964ec3b12b9ce17abf691ab26bfd3d824923a01c595be49cf9ed32/image-png/Screenshot%202026-12-30%20190906.png)
![](https://fabricate.hackclub-assets.com/31b3d14c0a46dba771accea08d14c49265e750503d284e22d9fefdc224a98e54/image-png/Screenshot%202026-12-30%20190912.png)
![](https://fabricate.hackclub-assets.com/1467d06e045fd25eb2a9a89c816c014db38b265e91dc60d0d043e4c59cef0a8a/image-png/Screenshot%202026-12-30%20190920.png)
![](https://fabricate.hackclub-assets.com/01bececdaebd027eeb27e8f0d6664ac4c14f290de2df7b3c439dfc9000c0bf42/image-png/Screenshot%202026-12-30%20190933.png)

Timelapse: https://lapse.hackclub.com/timelapse/yw9YITL7oYcA

**Total time spent: 1h**

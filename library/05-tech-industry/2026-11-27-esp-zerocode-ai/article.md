---
title: "Introducing ESP ZeroCode AI"
author: "Chirag Atal, Kedar Sovani, Amey Inamdar"
date: "2026-11-27"
type: "blog"
source: "https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/"
domain: "05-tech-industry"
language: "en"
retrieved: "2026-12-07"
---

# Introducing ESP ZeroCode AI

*Chirag Atal, Kedar Sovani, Amey Inamdar · 2026-11-27 · [原文](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/)*

![](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/featured_hu_1a4201682d65774c.webp)

## Introducing ESP ZeroCode AI

27 November 2026·6 mins·

[ESP-IDF](https://developer.espressif.com/tags/esp-idf/)[Beginner](https://developer.espressif.com/tags/beginner/)[announcement](https://developer.espressif.com/tags/announcement/)[zero-code](https://developer.espressif.com/tags/zero-code/)[AI](https://developer.espressif.com/tags/ai/)

![Author](https://developer.espressif.com/img/authors/chirag-atal_hu_f654858f6651c1a.webp)

![](https://developer.espressif.com/img/espressif_logo_only.webp)
Espressif author

[Chirag Atal](https://developer.espressif.com/authors/chirag-atal/)

[](https://github.com/chiragatal)

![Author](https://developer.espressif.com/img/authors/kedar-sovani_hu_d2632a335e8b45e3.webp)

![](https://developer.espressif.com/img/espressif_logo_only.webp)
Espressif author

[Kedar Sovani](https://developer.espressif.com/authors/kedar-sovani/)

[](https://github.com/kedars)[](https://www.linkedin.com/in/kedarsovani)[](https://twitter.com/kedarsovani)[](https://medium.com/@kedars)[](https://kedar.dumpstack.com)

![Author](https://developer.espressif.com/img/authors/amey-inamdar_hu_4dc073d1ee0164a3.webp)

![](https://developer.espressif.com/img/espressif_logo_only.webp)
Espressif author

[Amey Inamdar](https://developer.espressif.com/authors/amey-inamdar/)

[](https://www.linkedin.com/in/amey-inamdar-2b00561/)[](https://x.com/iamey)

Table of ContentsTable of Contents

AI can turn a prompt into embedded code. Getting that code to work on a specific board is harder. Pins, peripherals, memory limits, connectivity stacks and physical behavior all matter. Even firmware that compiles cleanly may not do what its creator intended.

We are excited to introduce ESP ZeroCode AI, built to close that gap. It does not stop at code: it works out what the device should do, writes the firmware for your board, has it reviewed and tested, and then helps you check it on the real hardware. Everything happens in the browser.

Here is the whole journey in five steps. The tour below is interactive: click **Next** and **Back**, or the dots, to step through it.

Describe your device in plain words: what it senses, what it does, what it works with.

The Product Expert asks a few quick questions, then gets to work.

The Product Expert writes down the features, controls and power-up behavior in plain words.

It draws the wiring diagram on the real pins of your board.

The Firmware Expert writes the code and builds it with ESP-IDF in the cloud.

A reviewer and the emulator check it. Anything that fails goes back with the evidence.

Run boots the real image on a virtual device, wired like your diagram.

Or flash your own board over USB, and the Testing Expert checks it with you.

Share the firmware, or the full source, with the Community.

Anyone can try it in their browser, flash it, or fork it into their own.

[Try it now](https://esp-zerocode.ai)

## Experts working together#

ESP ZeroCode AI is not only about writing code. Its aim is a better product at the end.

The **Product Expert** asks clarifying questions and captures the intended behavior, hardware and wiring. Early users have told us this conversation is one of the most enlightening parts of the experience: it brings up decisions about their product that they had not thought of yet.

The **Firmware Expert** writes the ESP-IDF source, compiles it for the target and has the code reviewed.

The **Testing Expert** checks the behavior on an emulator and guides testing on real hardware. When a test uncovers a problem, the findings go back to the Firmware Expert to fix.

![The Product Expert specifies, the Firmware Expert implements, the Testing Expert verifies; defects and evidence return to the Firmware Expert for fixes](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/img/three-experts_hu_f7fd616fb7024207.webp)

## Grounded in the ESP32 ecosystem#

ESP ZeroCode AI works with real chip and board definitions, rather than generic pin assumptions. At launch, its catalog spans eight Espressif SoCs, over 130 development boards and more than 400 parts, with boards from Espressif, M5Stack, Seeed Studio, Adafruit and more. The Product Expert uses the selected board’s pin map when it writes the spec and wiring for the device.

Firmware can combine capabilities across connectivity, interaction and AI, depending on the chip and hardware:

- **Connectivity:** Wi-Fi, Bluetooth LE, Matter over Wi-Fi or Thread, Zigbee, BLE Mesh, ESP-NOW, ESP RainMaker, MQTT and AWS IoT.
- **Interaction:** touchscreen displays, speakers and sound, a control page served by the device itself, and Bluetooth media remotes.
- **AI:** voice commands, trained models that classify sensor data on the device, plain-language commands understood offline, camera motion detection, and cloud AI agents.

An open library of reusable drivers, device types, behaviors and framework integrations supports firmware creation and lets contributors extend the catalog.

## Build and try, right in your browser#

Writing and building the firmware happen in the browser, and so does trying it. Before you have any hardware, you can run the firmware on a virtual device that is wired like your diagram. It boots the same image you would flash, and you can press its buttons and touch its screen.

![The Core-S3 Walkie-Talkie product page: a photo of two M5Stack CoreS3 units talking to each other, the prompt it was built from, and Try in browser, Flash, Download and Fork buttons](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/img/product-page_hu_8294f548398bcf2f.webp)A Community project, the [Core-S3 Walkie-Talkie](https://esp-zerocode.ai/community/products/core-s3-walkie-talkie): the prompt it was built from, with **Try in browser**, **Flash**, **Download** and **Fork**

![The T-Rex game running on a virtual ESP32-S31 board in the browser, with a list of what to look for beside it](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/img/try-in-browser_hu_e83788ed57a988c5.webp)[T-Rex](https://esp-zerocode.ai/community/products/t-rex-opt/try) running on a virtual ESP32-S31 board in the browser, with what to look for beside it

## Human in the loop: the agent tests on your hardware#

An emulator cannot tell you that a relay clicks, or that a 180 ms double-press is too quick for a thumb. Your board can, so the last test loop runs on it, and you do the checks that only a person can.

Plug your board in over USB and flash it from the browser, with nothing to install. The Testing Expert then gives you a checklist, watches the device log for the events that matter and flags crashes. You confirm what you see and hear, and anything that fails goes back to the Firmware Expert with the evidence.

![Flash from your browser: connect your board, flash the firmware in one click, and watch the device log as it starts](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/img/flash-from-browser_hu_953c2002ad01fda.webp)Flashing from the browser: connect the board, flash in one click, watch it start

## Your project, yours to share#

The output is a complete, editable ESP-IDF project with source, configuration and a flashable binary. Makers can continue in the browser; experienced developers can download the project into their usual ESP-IDF tools, add custom components and perform the additional validation needed for a commercial product.

Your projects are yours. They stay private unless you choose to publish them, and you can download the full source at any time. When you publish to the Community, you share either the firmware alone or the full source as well, and others can try it in their browser, flash it to their own board or fork it into a project of their own. Published code and binaries are shared under the Apache-2.0 license, and photos and descriptions under CC BY 4.0.

![The ESP ZeroCode AI Community page: a carousel of projects built by makers, including a Minecraft-style game, a music player, a robot arm and a reminder display](https://developer.espressif.com/blog/2026/11/introducing-esp-zerocode-ai/img/community_hu_641d3ded6c02be28.webp)What the [Community](https://esp-zerocode.ai/community) is building

The Community has already built a [Minecraft-style game](https://esp-zerocode.ai/community/products/minecraft) on the ESP32-S31, a [T-Rex runner](https://esp-zerocode.ai/community/products/t-rex-opt), a [music synthesizer](https://esp-zerocode.ai/community/products/music-synth), a [USB security key](https://esp-zerocode.ai/community/products/usb-security-key) and a [robot that plays Atari](https://esp-zerocode.ai/community/products/robo-atari) with a real joystick.

## Try it#

ESP ZeroCode AI is live at [esp-zerocode.ai](https://esp-zerocode.ai). Describe a device, watch it get built and tested, run it in your browser, and when you are ready, plug in a board.

We would love to see what you make, and to hear where we can improve the experience. Please reach out to [zerocode@espressif.com](mailto:zerocode@espressif.com) for any issues and feedback.

[](https://www.linkedin.com/shareArticle?mini=true&url=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&title=Introducing+ESP+ZeroCode+AI)[](https://twitter.com/intent/tweet/?url=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&text=Introducing+ESP+ZeroCode+AI)[](https://reddit.com/submit/?url=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&resubmit=true&title=Introducing+ESP+ZeroCode+AI)[](https://api.whatsapp.com/send?text=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&resubmit=true&title=Introducing+ESP+ZeroCode+AI)[](https://t.me/share/url?url=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&resubmit=true&title=Introducing+ESP+ZeroCode+AI)[](https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&quote=Introducing+ESP+ZeroCode+AI)[](mailto:?body=https%3A%2F%2Fdeveloper.espressif.com%2Fblog%2F2026%2F11%2Fintroducing-esp-zerocode-ai%2F&subject=Introducing+ESP+ZeroCode+AI)

## Related

![ESP-IDF Tools Local MCP Server: Build, Flash, and Manage Projects from Your AI Assistant](https://developer.espressif.com/blog/2026/04/esp-idf-tools-mcp-server/featured_hu_e57b4f498d143a27.webp)

[ESP-IDF Tools Local MCP Server: Build, Flash, and Manage Projects from Your AI Assistant](https://developer.espressif.com/blog/2026/04/esp-idf-tools-mcp-server/)

28 April 2026·10 mins

[ESP-IDF](https://developer.espressif.com/tags/esp-idf/)[MCP](https://developer.espressif.com/tags/mcp/)[AI](https://developer.espressif.com/tags/ai/)[idf.py](https://developer.espressif.com/tags/idf.py/)[EIM](https://developer.espressif.com/tags/eim/)

![GitHub Copilot Now in Espressif-IDE with Copilot4Eclipse](https://developer.espressif.com/blog/2025/02/github-copilot-in-espressif-ide/featured-copilot_hu_3e3c001285dfa059.webp)

[GitHub Copilot Now in Espressif-IDE with Copilot4Eclipse](https://developer.espressif.com/blog/2025/02/github-copilot-in-espressif-ide/)

13 February 2025·2 mins

[Espressif-IDE](https://developer.espressif.com/tags/espressif-ide/)[GitHub Copilot](https://developer.espressif.com/tags/github-copilot/)[IDE](https://developer.espressif.com/tags/ide/)[AI](https://developer.espressif.com/tags/ai/)[ESP-IDF](https://developer.espressif.com/tags/esp-idf/)

![Introducing Private AI Agents Platform](https://developer.espressif.com/blog/2025/12/annoucing_esp_private_agents_platform/featured-ai-agents_hu_4b56c87f746586d3.webp)

[Introducing Private AI Agents Platform](https://developer.espressif.com/blog/2025/12/annoucing_esp_private_agents_platform/)

9 December 2025·7 mins

[AI](https://developer.espressif.com/tags/ai/)[Agents](https://developer.espressif.com/tags/agents/)[IoT](https://developer.espressif.com/tags/iot/)[LLM](https://developer.espressif.com/tags/llm/)[ESP32](https://developer.espressif.com/tags/esp32/)

---

[← Safe GPIOs under IEC 60730 Class C: Hardware Inversion and Dual-Core Reciprocal Testing on ESP32-P4](https://developer.espressif.com/blog/2026/11/iec-60730-class-c-safe-gpio-esp32-p4/)26 November 2026
[Schematik: from a one-line idea to an ESP32-C6 touchscreen gadget →](https://developer.espressif.com/blog/2026/11/schematik-esp32-c6-idea-to-board/)30 November 2026

↑

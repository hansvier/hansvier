<!-- Hansvier Lintjewas · GitHub profile · homelab dashboard theme -->
<p align="center">
  <img src="assets/dashboard/banner-orbit.svg" width="100%" alt="Hansvier Lintjewas, IT Infrastructure. Night sky banner with a small planet named reiv-lab and a satellite in orbit."/>
</p>

<p align="center">
  <a href="#whoami"><code>~/about</code></a> &nbsp;
  <a href="#live"><code>~/live</code></a> &nbsp;
  <a href="#builds"><code>~/builds</code></a> &nbsp;
  <a href="#nodes"><code>~/nodes</code></a> &nbsp;
  <a href="#services"><code>~/services</code></a> &nbsp;
  <a href="#stack"><code>~/stack</code></a> &nbsp;
  <a href="#field-work"><code>~/field-work</code></a> &nbsp;
  <a href="#learning"><code>~/learning</code></a>
</p>

<h3 id="whoami"><code>$ whoami</code></h3>

<img src="assets/dashboard/terminal.svg" width="100%" alt="Terminal: Hansvier Lintjewas, IT Infrastructure Professional in Batam, Indonesia. I work across networking, servers, CCTV and access control, and I build small internal tools when the job needs one."/>

<h3 id="live"><code>$ watch --live ~/widgets</code></h3>

<sub>Refreshed every morning at 08.00 WIB by GitHub Actions.</sub>

<!-- APOD:START -->
<sub>NASA Astronomy Picture of the Day loads here after the first daily refresh.</sub>
<!-- APOD:END -->

<p>
  <img src="assets/live/stats.svg" width="49%" alt="GitHub stats: public repositories, commits this year and top languages"/>
  <img src="assets/live/weather.svg" width="49%" alt="Current weather in Batam"/>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/hansvier/hansvier/output/snake-dark.svg"/>
  <img src="https://raw.githubusercontent.com/hansvier/hansvier/output/snake-light.svg" width="100%" alt="A snake eating my GitHub contribution graph"/>
</picture>

<h3 id="builds"><code>$ ls ~/builds</code></h3>

<sub>Made by justreiv. Repositories are on their way.</sub>

| Project | What it does | Stack | Status |
| :--- | :--- | :--- | :--- |
| **reiv-backup** | Desktop app that backs up a whole Android phone to the homelab over SSH, with checksums and clear error codes | Rust, Tauri, ADB, SSH | `v0.1 testing` |
| **reiv-dap** | Android music player with its own audio engine. Streams from my music server and sends bit-perfect audio to a USB DAC when the phone allows it | Kotlin, Android, Subsonic API | `v0.1 on device` |
| **reiv-scan** | Windows tool that finds and lists lab network devices through a WireGuard tunnel | Windows, WireGuard | `building` |
| **reiv-disk** | USB flash drive formatter with a friendly interface. Linux first, Windows later | Rust, Linux | `building` |
| **reiv-lab** | The Proxmox homelab behind all of this: VMs, backups, a self-hosted music server and a VoIP lab | Proxmox, Debian, Tailscale | `running` |

<h3 id="nodes"><code>$ pvesh get /nodes</code></h3>

<img src="assets/dashboard/nodes.svg" width="100%" alt="Six fictional homelab nodes with made-up IP addresses: gw-batam, pve-kopisusu, nas-gudang, pbx-halo, cctv-mata and ai-ngopi."/>

<sub>Every hostname, IP and number on this panel is made up. The real lab stays behind the firewall.</sub>

<h3 id="services"><code>$ systemctl list-units --type=service</code></h3>

| Service | Node | Port | Status |
| :--- | :--- | :--- | :--- |
| Proxmox VE | `pve-kopisusu` | `8006` | `active` |
| Tailscale mesh | `gw-batam` | `41641` | `active` |
| Asterisk PBX | `pbx-halo` | `5060` | `active` |
| MQTT broker | `pve-kopisusu` | `1883` | `active` |
| Music server | `nas-gudang` | `4533` | `active` |
| Local AI | `ai-ngopi` | `11434` | `brewing` |

<h3 id="stack"><code>$ apt list --installed</code></h3>

**Network**<br/>
<img src="https://img.shields.io/badge/Cisco-132433?style=flat-square&logo=cisco&logoColor=68D6D2" alt="Cisco"/>
<img src="https://img.shields.io/badge/MikroTik-132433?style=flat-square&logo=mikrotik&logoColor=white" alt="MikroTik"/>
<img src="https://img.shields.io/badge/Ubiquiti-132433?style=flat-square&logo=ubiquiti&logoColor=6AAEFF" alt="Ubiquiti"/>
<img src="https://img.shields.io/badge/Aruba-132433?style=flat-square" alt="Aruba"/>
<img src="https://img.shields.io/badge/TCP%2FIP-132433?style=flat-square" alt="TCP/IP"/>
<img src="https://img.shields.io/badge/VLAN-132433?style=flat-square" alt="VLAN"/>

**Systems**<br/>
<img src="https://img.shields.io/badge/Linux-132433?style=flat-square&logo=linux&logoColor=E9C56B" alt="Linux"/>
<img src="https://img.shields.io/badge/Debian-132433?style=flat-square&logo=debian&logoColor=FA4B77" alt="Debian"/>
<img src="https://img.shields.io/badge/Ubuntu-132433?style=flat-square&logo=ubuntu&logoColor=E95420" alt="Ubuntu"/>
<img src="https://img.shields.io/badge/Fedora-132433?style=flat-square&logo=fedora&logoColor=7AAAF2" alt="Fedora"/>
<img src="https://img.shields.io/badge/Proxmox%20VE-132433?style=flat-square&logo=proxmox&logoColor=E9A354" alt="Proxmox VE"/>
<img src="https://img.shields.io/badge/Tailscale-132433?style=flat-square&logo=tailscale&logoColor=white" alt="Tailscale"/>

**Code**<br/>
<img src="https://img.shields.io/badge/PHP-132433?style=flat-square&logo=php&logoColor=A7A9E8" alt="PHP"/>
<img src="https://img.shields.io/badge/JavaScript-132433?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript"/>
<img src="https://img.shields.io/badge/Python-132433?style=flat-square&logo=python&logoColor=7EC0EE" alt="Python"/>
<img src="https://img.shields.io/badge/Kotlin-132433?style=flat-square&logo=kotlin&logoColor=B18CFF" alt="Kotlin"/>
<img src="https://img.shields.io/badge/Rust-132433?style=flat-square&logo=rust&logoColor=E9A354" alt="Rust"/>
<img src="https://img.shields.io/badge/Bash-132433?style=flat-square&logo=gnubash&logoColor=A7D38C" alt="Bash"/>
<img src="https://img.shields.io/badge/MySQL-132433?style=flat-square&logo=mysql&logoColor=8DB9E0" alt="MySQL"/>
<img src="https://img.shields.io/badge/HTML%20%26%20CSS-132433?style=flat-square&logo=html5&logoColor=F47B55" alt="HTML and CSS"/>
<img src="https://img.shields.io/badge/Git-132433?style=flat-square&logo=git&logoColor=F05032" alt="Git"/>

**Physical security and IoT**<br/>
<img src="https://img.shields.io/badge/Paxton%20Net2-132433?style=flat-square" alt="Paxton Net2"/>
<img src="https://img.shields.io/badge/HID-132433?style=flat-square" alt="HID"/>
<img src="https://img.shields.io/badge/Hikvision-132433?style=flat-square&logo=hikvision&logoColor=F36E77" alt="Hikvision"/>
<img src="https://img.shields.io/badge/Vivotek-132433?style=flat-square" alt="Vivotek"/>
<img src="https://img.shields.io/badge/IP%20CCTV-132433?style=flat-square" alt="IP CCTV"/>
<img src="https://img.shields.io/badge/MQTT-132433?style=flat-square&logo=mqtt&logoColor=C49BEA" alt="MQTT"/>
<img src="https://img.shields.io/badge/Asterisk-132433?style=flat-square&logo=asterisk&logoColor=E9A354" alt="Asterisk"/>

<h3 id="field-work"><code>$ ls ~/field-work</code></h3>

| Name | What it is |
| :--- | :--- |
| **Cisco IP phone lab** | Physical Cisco IP phones on an Asterisk PBX over SIP and TFTP |
| **MokoSmart IoT monitoring** | BLE beacon telemetry over MQTT into a web monitor |
| **Pacific IT Hub** | Internal workspace for documentation, tools and remote access |
| **CCTV and access control** | Field work on IP cameras, NVRs, card readers and magnetic locks |

<h3 id="learning"><code>$ cat /var/log/learning.queue</code></h3>

<img src="assets/dashboard/learning.svg" width="100%" alt="Learning queue: advanced routing and segmentation, Linux administration and automation, self-hosted services and observability, local AI with homelab infrastructure."/>

---

<p align="center">
  <code>Build. Troubleshoot. Learn. Improve.</code><br/>
  <sub>[ ok ] visitor connected · thanks for stopping by</sub>
</p>

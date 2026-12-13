<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Robert Drake">
</picture>

## (⌐■_■) DeDe: Deauth Detector

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dede-dark.svg">
  <img src="assets/dede-light.svg" width="100%" alt="DeDe reports what is attacked, what is known about the attacker, and where the attacker is.">
</picture>

A Wi-Fi deauth attack detector for Linux.

The addresses in a deauth frame are forged, so DeDe lists them as targets. It describes the attacker by signal strength, frame shape, and its name if it broadcasts one. Pwnagotchis do. `(⌐■_■)☞ (◕‿‿◕)`

- Tells attacks apart from a network's normal disconnects
- Tracks one attacker roaming across several networks
- Writes an HTML report per attack
- Locates the attacker on a map with three or more sensors

```bash
git clone https://github.com/bobertdrake/DeDe.git
cd DeDe && pip install ".[tray]"
dede --iface wlan0 --name office
```

v0.2.0, MIT. Not yet tested against live attacks.

**[github.com/bobertdrake/DeDe](https://github.com/bobertdrake/DeDe)**

## Origin story: FalconryLab

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/origin-dark.svg">
  <img src="assets/origin-light.svg" width="100%" alt="The FalconryLab falcon in ASCII, beside a summary: a field app and library for falconers, built by one person.">
</picture>

I'm a falconer. [FalconryLab](https://falconrylab.com) is an iPhone app for people who fly birds of prey. It tracks a bird's weight, feeding, training sessions and hunts, and it works without signal, because there usually isn't any where we fly. Alongside it is a [library of 100+ free articles](https://falconrylab.com/learn) on the craft.

I built all of it: the app, the server, the sign-in, the team roles, and the production systems it runs on. Before that I was the IT and network admin for small logistics companies.

Building every layer of one thing showed me how applications are put together and where they break. The security tools came out of that.

## Loadout

- **Tools:** Kali, Wireshark, Burp Suite, bettercap, Nmap, Wazuh
- **Languages:** Python, Swift, TypeScript
- **Now:** Security+, Hack The Box

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg">
  <img src="assets/footer-light.svg" width="100%" alt="The birds don't wait. Neither does the code.">
</picture>

<p align="center"><a href="https://robdrake.dev">robdrake.dev</a></p>

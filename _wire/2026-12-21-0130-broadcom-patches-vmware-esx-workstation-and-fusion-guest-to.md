---
layout: wire
title: "Broadcom Patches VMware ESX, Workstation and Fusion Guest-to-Host Flaws"
date: 2026-12-21 01:30:05 +00:00
summary: "Broadcom fixed 13 VMware flaws across ESX, vCenter, Workstation, Fusion and Remote Console on December 17. Three critical bugs may let someone with admin rights inside a guest run code on the host. They work via 3D graphics on ESX, Workstation and Fusion, or via VMXNET3 adapters or 9PFS shared folders on the desktop products. Broadcom said the flaws were privately reported."
description: "Broadcom fixed 13 VMware flaws across ESX, vCenter, Workstation, Fusion and Remote Console on December 17. Three critical bugs may let someone with admin rights inside a guest run code on the host. They work via 3D graphics on ESX, Workstation and Fusion, or via VMXNET3 adapters or 9PFS shared folders on the desktop products. Broadcom said the flaws were privately reported."
action: "Patch ESX 9.1.x.x to ESXi-9.1.2.0-25946735, 9.0.x.x to ESXi-9.0.2.0200-25953133, 8.0 to ESXi80U3m-25926933, and Workstation and Fusion to 26H2. Broadcom's advisory lists vCenter fixes; disabling 3D graphics may reduce exposure but needs guest reboots."
post_line: "Attackers with admin rights in a guest VM may run code on the host; Broadcom says the flaws were privately reported."
urgent: false
cves: ["CVE-2026-149556", "CVE-2026-149557", "CVE-2026-149558", "CVE-2026-149568", "CVE-2026-149565", "CVE-2026-149559", "CVE-2026-149560", "CVE-2026-149563", "CVE-2026-149561", "CVE-2026-149562", "CVE-2026-149564", "CVE-2026-149566"]
quick: true
status: ""
advisory: {"title": "Support Content Notification - Support Portal - Broadcom support portal", "url": "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937", "source": "support.broadcom.com"}
beat: "flaw"
sources:
  - {"title": "Critical VMware Flaws Could Enable VM Escape and Arbitrary Code Execution on Hosts", "url": "https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html", "source": "The Hacker News"}
  - {"title": "Three critical VMware vulns allow attackers to execute code on the host", "url": "https://www.theregister.com/virtualization/2026/12/18/three-critical-vmware-vulns-allow-attackers-to-execute-code-on-the-host/5317592", "source": "The Register"}
  - {"title": "Support Content Notification - Support Portal - Broadcom support portal", "url": "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937", "source": "support.broadcom.com"}
---

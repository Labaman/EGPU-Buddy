# Legion Go S experimental profiles

**Historical reference for the installed 51c711b build and rollback.**
Integration c6c2035 ignores this file and uses upstream AMD tuning.
See the [current integration](../integration_eGPU.md) for boot policy.

Bazzite rpm-ostree, Legion Go S 83N6, AMD/Intel installation only. NVIDIA,
SteamOS and CachyOS retain their original paths. These are local experiments.
Keep the dock configuration and other kernel settings constant across tests.

Use the optional administrator-owned file
`/etc/nv-egpu-buddy/legion-go-s.conf` (root:root, mode 0644).
Write one exact assignment per line, without quotes or spaces.
Missing, unknown or duplicate values select upstream behavior for that key.
The file is read as data. The installer does not create it.

| Run | kernel_profile | amd_tuning |
|---|---|---|
| A | upstream | upstream |
| C | distribution | upstream |
| D | distribution | automatic |
| B | upstream | automatic |

Example for C

```ini
kernel_profile=distribution
amd_tuning=upstream
```

The distribution setting stops Buddy requiring or appending the five PCIe
and Thunderbolt tokens. It preserves any existing pci= tokens. It works even
when undocked so Selfheal can check the intended policy. It leaves the
separate IOMMU policy, NVIDIA options and runtime port guards alone. Verify
the effective DMA policy separately if translated DMA is required.

## Primary configuration on 29 December 2026

Use the C file above with three administrator-managed boot arguments on the
tested Legion Go S 83N6, AG02 and RX 9060 XT. This combination has no new
profile key. The original C measurements used none of these arguments.

```text
pci=realloc=on,hpmemsize=512M,hpmemprefsize=16G
pcie_ports=native
thunderbolt.host_reset=0
```

Keep the existing Bazzite EAC settings including `iommu.passthrough=0`.
Exclude `iommu=pt`, `noaer`, `pcie_aspm=off` and `thunderbolt.clx=0`.
Native port services and resource reservations affect other ports too.
This is a local choice for one machine. Retain the distribution policy
so Selfheal does not enforce the full upstream set.

Compare both `/proc/cmdline` and `rpm-ostree kargs` with the saved baseline.
Check the entire pci= token and any conflicting or duplicate options.
Buddy checks only its required tokens. Verify AER on the actual RX root
port, host_reset=N, CLx enabled, default ASPM, translated DMA and
`ujust check-anticheat`. Expect manual DPM, 3D_FULL_SCREEN and the keeper
on RX. See [measurements](../agent-context/LABAMAN.md#lab-035).

The previous D deployment and its matching saved configuration are the
rollback pair. Restore both parts for D and compare with the saved arguments.
A boot entry alone does not establish which tuning file will be used.

## Historical migration from A to plain C

The following example assumes the exact original A arguments. It does
not apply to the December 29 configuration.

Selecting this profile does not remove existing arguments. Compare
`rpm-ostree kargs` with the pre-install snapshot. Only after verifying ownership
of all five tokens, save a rollback copy, install the matching helpers and
Selfheal templates, select distribution, then stage the change with

```sh
sudo rpm-ostree kargs \
  --delete=pci=realloc=on,hpmemsize=512M,hpmemprefsize=16G,noaer \
  --delete=pcie_aspm=off --delete=thunderbolt.host_reset=0 \
  --delete=thunderbolt.clx=0 --delete=pcie_ports=native
```

Before reboot, compare the token diff and run
`/usr/local/sbin/egpu-kernel-cmdline --written`. The helper checks required
tokens only. Verify removal separately. To restore A from this exact C,
select upstream for both keys and repeat the command using
`--append-if-missing=` instead of `--delete=` for the same five arguments.
Verify the result against the saved configuration. Leave user-supplied tokens
alone. Keep the previous boot entry available. Remove the local profile when
retiring the experiment.

Automatic applies only to the removable RX 9060 XT (1002:7590).
Buddy skips tuning on attach, bringup and resume, skips pre-sleep DPM writes,
and does not launch the keeper. Runtime PM, Safe Detach, CEC and port
protection remain unchanged. Change profiles between boots. Editing the
file cannot unload a running copy of the old keeper or reset an already
tuned card. Verify DPM level and profile after boot. Other software can
still change them.

After every boot check /proc/cmdline, Selfheal, IOMMU, EAC readiness,
BAR size, actual render nodes, DP and eDP. Test Safe Detach before unplugging.
Distribution settings can expose hotplug failures. Unknown devices should
keep the default profile.

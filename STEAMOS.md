# Legion Go S · SteamOS AMD display trial

Experimental Labaman fork based on Buddy 0.7.328 (51752af). Use a clean SteamOS installation. The Legion Go S hardware tests used 0.7.326 with local patches. This 0.7.328 build has only been tested in simulation. Do not install a release over this checkout.

## Before installation

Back up personal data and saves off the device before replacing the OS. Start SteamOS in Desktop Mode with the AG02 unplugged. Use Konsole as the normal login user. Set a sudo password with `passwd` if needed. Install Decky Loader first if you want the Game Mode screen cards. The installer skips the plugin if ~/homebrew/plugins is absent. Do not install Buddy separately through Decky. Keep Buddy automatic updates off and decline updates during the trial.

Avoid all-ways-egpu, legacy Nix graphics overrides, custom panel services and Cardwire patches. If another Buddy installation exists, stop and inspect it. Check `command -v git python3 modetest steamos-readonly`. Stop on missing tools. Do not disable read-only mode or change packages manually to work around a failed check.

**Boot policy** Both modes use the upstream SteamOS installer and Selfheal. They can change GRUB and reapply kernel arguments, including iommu=pt, pcie_aspm=off, thunderbolt.clx=0, thunderbolt.host_reset=0, pcie_ports=native and pci=...noaer. This differs from the Bazzite profile and may affect power management and anti-cheat compatibility. Review the printed WANT line. If you do not accept this policy, stop before INSTALL and ask Codex to review. The installation can also replace the Decky plugin and restart its loader.

## Install once

```bash
cd "$HOME" &&
git clone --branch test/steamos-amd --single-branch https://github.com/Labaman/EGPU-Buddy.git EGPU-Buddy-steam &&
cd EGPU-Buddy-steam &&
git merge-base --is-ancestor 51752af HEAD &&
git rev-parse HEAD &&
bash steam-trial install
```

Type INSTALL only after reviewing the settings. Read any experimental hardware warning. Accept the kernel parameter prompt to use the stock baseline. If an error appears, stop and save the output. Do not attach the dock. On success reboot once undocked. In KDE run:

```bash
cd ~/EGPU-Buddy-steam && bash steam-trial status
```

Expected AMD install, mode A, no missing kernel parameters and no unexpected DIFFERS or MISSING lines. The version alone cannot identify the fork. Status compares the four display source files with Selfheal and runs the installer comparison for templated live files. If checks fail, stay undocked and share the output privately. Do not publish raw diagnostic logs.

## Compare A and B

1. A is the stock SteamOS display path inside this fork. After verification, shut down fully. Connect DP to the RX, power the AG02, connect USB4 and start the Legion. Record whether the dock stays powered, where Steam appears and whether the internal backlight goes fully dark.
2. With the dock attached, select the internal screen in Buddy. Check whether the monitor goes dark. Return directly to KDE and inspect SDR colors. Record whether HDR was actually active in Game Mode. Retain the same monitor, HDR settings, cables and boot parameters for B.
3. In KDE run `cd ~/EGPU-Buddy-steam && bash steam-trial on && bash steam-trial status`. Choose the same starting screen as in A and repeat in a fresh Game Mode session. The marker /etc/nv-egpu-buddy/amd-display-test enables the trial. It persists across boots. The original eight-second fallback stays in place. Check for double actions at that point. A missing helper log does not count as a successful B test.
4. After confirming display recovery, test short sleep on external output, then Horizon resume. Check which GPU actually renders the game on the handheld. Test Safe Detach separately in KDE and Game Mode. Save work first. Never unplug live USB4 before Safe to unplug.
5. Return to A with `cd ~/EGPU-Buddy-steam && bash steam-trial off` in KDE, then start a fresh session. This disables the display experiment and the trial KDE logout and reconnect fixes. It does not roll back boot arguments. If a screen stays dark, try a TTY, sign in and disable the trial there. Shut down before disconnecting the dock. For full removal inspect `uninstall.sh` and saved boot configuration first.

## Resume with Codex

Open ~/EGPU-Buddy-steam as the project. Speak Russian to Labaman. Read AGENTS.md and this document. The goal is an upstream MVP for Legion Go S 83N6, Ryzen Z1 Extreme, AOOSTAR AG02 USB4 dock, Gigabyte RX 9060 XT and DP monitor. Compare the original SteamOS AMD route with the opt-in display helper. Decide scope from evidence. Preserve NVIDIA, Intel and stock routing. No CachyOS hardware claims.

First read git status, HEAD, OS build, kernel, current command line, boot history, trial status and actual DRM topology. Identify the mode before suggesting a change. Check journalctl --user -b for selecting connector, opening DRM node, Buddy panel and Buddy DP, plus the system journal for link failures and sleep. Verify the Gamescope invocation ID, parent lifetime and DRM access. Check DPMS and enabled, not brightness alone. Distinguish the eight-second fallback from a helper hold. Never assume card or render node numbers. Get specific consent before live changes and agree the exact text of every public message.

On Bazzite 45, 49f39a9 passed both directions and SDR recovery. Horizon resumed after 83 seconds of s2idle with a brief panel flash. Earlier SteamOS before Buddy had washed-out colors and dock cold-start issues. The PQ mechanism remains unconfirmed there. See Labaman/my-nix-deck-test for history only. The Bazzite profile retained iommu.passthrough=0, thunderbolt.host_reset=0 and pcie_ports=native without iommu=pt, pcie_aspm=off, thunderbolt.clx=0 or noaer. Do not copy it blindly. PR #18 and issue #19 concern kernel policy. No display PR has been sent. Keep be4a92e and 49f39a9 as separate upstream candidates. Never submit this trial branch upstream.

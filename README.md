# 4G LTE Fading-Channel Performance Testbed (srsRAN 4G + Open5GS + ZeroMQ)

Course project for **Wireless Communication** (An-Najah National University).
A fully software-based 4G LTE network on a single Ubuntu Server VM, used to measure how
3GPP fading channels and bandwidth affect LTE throughput, latency and attach success.

## What it is
- **Core:** Open5GS EPC (MME, HSS, SGW, SMF, UPF) with MongoDB and the WebUI for SIM provisioning.
- **RAN:** srsRAN 4G eNB and UE connected by a **ZeroMQ virtual radio** (no RF hardware).
- **Channel:** srsUE built-in channel emulator (DL) with EPA-5, EVA-70, ETU-300 fading.
- **Experiment:** 4 channel conditions x 2 bandwidths (25 / 50 PRB) x 3 repetitions = 24 automated runs,
  measuring DL/UL throughput (iperf3), RTT (ping) and attach success.

## Why
A ZeroMQ testbed has no propagation, so it behaves like an ideal channel. In our runs the AWGN option
left the throughput unchanged (27.7-30.5 Mbps from 30 dB to 0 dB). In srsRAN's `channel.cc` the noise is
set as `n0 = signal_power - snr`, i.e. the SNR is relative to a configured reference level, not to the true
signal level. Fading models act on the signal itself and do change the link, so they are used as the channel variable.

## Main results (50 PRB, DL)
| Channel | DL throughput (Mbps) | Attach |
|---|---|---|
| None (ideal) | 30.73 | 3/3 |
| EPA-5 | unstable: ~27 or ~1-2 (median 26.72) | 3/3 |
| EVA-70 | 19.83 | 2/3 |
| ETU-300 | 6.91 | 2/3 |

The ideal channel scales linearly with bandwidth (15.5 Mbps at 25 PRB). Absolute values describe this
VM-based software setup, not a real deployment.

## Limitations
- Only 3 repetitions per configuration; everything runs in one VM.
- EPA-5 shows bimodal behavior that we could not fully explain.
- A measured AWGN curve is **not** included. `scripts/run3_awgn_noise_floor.sh` is a prepared,
  not yet executed, calibration-free sweep. The paper gives only an analytical AWGN reference.

## Repository layout
```
scripts/run2.sh                    # fading x bandwidth experiment (24 runs)
scripts/run3_awgn_noise_floor.sh   # optional AWGN noise-floor sweep (not yet run)
scripts/plot.py                    # summary table and figures from the CSV
results/results2.csv               # raw results
figures/                           # generated plots
```

## How to use (short)
1. Install Ubuntu Server 22.04, Open5GS (MongoDB, WebUI, Node.js v20) and build srsRAN 4G with ZeroMQ.
2. Add a SIM in the WebUI (port 9999) matching the UE config; set the MME PLMN 001/01, TAC 7, `mme_addr = 127.0.0.100`.
3. Copy the srsRAN config to `/root/.config/srsran` (the scripts run with `sudo`).
4. Run `sudo ./scripts/run2.sh`, then `python3 scripts/plot.py`.

> **Security:** the SIM keys (K, OPc) in the config files are test values. Replace them with placeholders before publishing configs.

## Tech
`srsRAN 4G` `Open5GS` `ZeroMQ` `LTE` `iperf3` `Ubuntu 22.04` `VMware`

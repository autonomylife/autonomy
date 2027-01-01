# Portable Power Runtime Planner

How long could your portable power station run a router, light or laptop? Compare two household load plans using one battery and see the estimated capacity required to meet a target.

**Free, offline, zero dependencies.** Download [index.html](index.html) using GitHub's file download control, then open the saved file in a browser. No installation, account, API key, server or internet connection is required. Edit device watts and duty cycles, and optionally export a local text report. All example values are illustrative.

## Example

A 500 Wh battery, 80% usable capacity and 90% conversion efficiency gives 360 Wh estimated output energy. With a 45 W average load, estimated runtime is 8 hours. Reducing the average load to 25 W gives 14.4 hours. The estimates change as you edit the assumptions.

## Calculation

- Output energy in Wh = rated Wh × usable fraction × conversion efficiency.
- Average load in W = sum of running W × duty fraction for each device.
- Estimated runtime in h = output Wh / average W.
- Rated capacity needed = target h × average W / (usable fraction × conversion efficiency).

Use measured or manufacturer-supplied values. If the battery figure already represents usable output energy, set both factors to 100%. A zero load has no meaningful finite runtime estimate. Zero usable energy cannot meet a positive load.

The model is deliberately simple. It does not evaluate startup surge, inverter rating, battery aging, low-load standby losses, temperature or electrical compatibility. Verify equipment specifications and actual performance. Do not use the calculation as a guarantee of backup power or for critical equipment.

## Tests

Run `node --test test.cjs` with Node.js. The tests execute the math embedded in the HTML itself.

## About

This standalone tool was written independently for **AUTONOMY OPEN**. It contains no production AUTONOMY application code, user data, account functionality, secrets or third-party dependencies. See the [project overview](../../README.md) and [security reporting policy](../../SECURITY.md). The MIT license in this folder applies only to the independently authored tool and its test code, not to the AUTONOMY product, its brand, or any other repository contents.

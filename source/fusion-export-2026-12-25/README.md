# Fusion 360 export — 2026-12-25 (corrected, 02:31)

These are the original, untouched files exported from Fusion 360 for the **Viterbo Payload Standard** assembly. They are the primary source for the recovered payload and avionics plate dimensions in this organization.

| File | Size | What it is |
|---|---:|---|
| `Viterbo Payload Standard.step` | 68,648,792 bytes | STEP AP242 neutral CAD export of the whole assembly (plates, sleeves, standoffs, M3 press-fit inserts). Contains product/solid names such as `Bottom Plate`, `Avionics Plate`, `M3 Press Fit Insert`, `Standoff`. |
| `Viterbo Payload Standard.f3z` | 41,762,875 bytes | Fusion 360 archive (native editable project), includes the `.f3d` design and manifest. |
| `Viterbo Payload Standard.zip` | 53,836,157 bytes | Inventor-format assembly and part files (`.iam`, `.ipt`): `Part6.ipt`, `Viterbo Payload Standard.iam`, `93090A646_Press-Fit Threaded Standoffs v1.ipt`, `95117A499_Press-Fit Nut for Soft Metal and Plastic.ipt`. |

## SHA-256 (of the attached originals)

```
62ccfd1cd9bfc109447fbc3dd7b2b7e5fcafb9676ac37df643aba2aadd160409  Viterbo Payload Standard.f3z
c2dceb4092d1177ac459c63bfd9fd6b0b78a632858b1f6b670dd9fd43548fa80  Viterbo Payload Standard.step
38f57e3d0fa6cf8283314446f70691e2619779c81841c856548515497c0ac74c  Viterbo Payload Standard.zip
```

## Important note — corrected export

An earlier export from 02:16 on the same day was missing the **two connector cut-outs in the Bottom Plate**. The 02:31 export kept here adds them:

- Ellipse **35 × 15 mm** centred at **(0, +80)**
- Rounded slot **50 × 20 mm**, corner radius **5 mm**, centred at **(0, -55)**

Both plates now have these cut-outs, aligned in plan. The recovered dimensions and Python CAD model in this repository correspond to this corrected 02:31 export.

## Provenance

Provided by Jon Fortney (HawkWorks alumnus) on 2026-12-25. These files are archived unmodified; do not overwrite them. Extracted dimensions and derived models live elsewhere in the repository.

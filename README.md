# cvkit cameras

An open database of how to connect to IP security cameras: RTSP main and sub-stream URLs, snapshot and MJPEG URLs,
default ports, factory-default logins as vendors publish them, ONVIF support, how to set up a sub-stream for analytics,
known quirks, and how each brand can be discovered on a network. It's the reference behind cvkit's camera discovery
and setup tools, and anyone building an NVR, Home Assistant integration or video pipeline is welcome to use it.

| File | What |
|---|---|
| `data/brands.json` | 33 entries (31 brands, plus generic Xiongmai/XMEye modules and generic ONVIF paths). Placeholders: `{user} {pass} {ip} {port} {channel}`. |
| `data/models.csv` | 383 rows: `brand, model, stream, url_pattern, protocol, port, source`. |
| `data/tested.csv` | Cameras we have connected to ourselves, with codec, resolution and frame rate as observed. |
| `data/fragments/` | One JSON file per brand plus model CSVs. Edit these, then run `python3 tools/merge.py`. |

## Where the data comes from

- **Manufacturer documentation first:** support articles, user manuals, HTTP/CGI API specifications. Every pattern carries the URL it came from, and every manual is linked rather than copied (manuals stay the vendors' copyright).
- **Secondary sources are labelled** (Frigate, go2rtc, Home Assistant docs and similar), and anything we couldn't confirm from vendor text is marked `(unverified)`.
- **Model numbers in `models.csv`** are partly from general knowledge; the `source` column backs the URL pattern, not always the model number.
- **No aggregator data:** we did not copy from camera-URL aggregator sites. iSpyConnect's terms forbid automated access and use for competing software, so none of its data is here.
- **No real credentials:** only factory defaults as vendors publish them, which you should change.

## How cvkit uses it (and a suggested discovery order)

1. ONVIF WS-Discovery, then `GetStreamUri` / `GetSnapshotUri`. Watch for non-standard ONVIF ports (Tapo 2020, Foscam 888, XMEye 8899).
2. Vendor discovery in parallel: Hikvision SADP (UDP 37020, also finds Ezviz and OEMs and shows unactivated devices), Dahua DHDiscover (UDP 37810), Axis mDNS/SSDP, XMEye (TCP 34567).
3. Identify the brand, then probe its patterns; generic ONVIF paths last.
4. Use only the owner's logins, URL-encode passwords, and pace attempts: Hikvision and Dahua lock accounts.
5. For analytics, use an H.264 sub-stream at 10–15 fps and turn off "smart codec" features (H.264+/H.265+, Smart Codec, Zipstream, WiseStream and so on).

## Contributing

Corrections and new brands are very welcome. Open a pull request against `data/fragments/`, include a source link for every
URL pattern, and add a row to `data/tested.csv` if you've connected to the camera yourself (never include real credentials or addresses).

Licence: MIT (see `LICENSE`). Part of [cvkit](https://cvkit.net).

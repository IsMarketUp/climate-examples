# IsMarketUp Climate examples

The IsMarketUp Climate is a daily crypto market index from −4 to +4. It comes out every morning after the 06:00 UTC edition of [IsMarketUp](https://ismarketup.com). This repository shows how to display it or read it in a few lines.

Everything is free. There is no key and no account. The API allows up to 100 requests per minute from one address.

## Examples

| File | What it does |
|---|---|
| `examples/iframe.html` | The live gauge in one iframe |
| `examples/image.html` | The same gauge as a PNG, for newsletters and forums |
| `examples/browser.html` | The latest value read with `fetch` in a web page |
| `examples/latest.mjs` | The latest value in Node.js 18 or later |
| `examples/history.py` | The last seven days in Python, with no extra package |
| `examples/history.sh` | The full history as a CSV file |

The iframe example needs a page served over http or https. Opened straight from the disk, the frame stays empty.

## Endpoints

- Latest value: https://ismarketup.com/api/climate
- History: https://ismarketup.com/api/climate/history
- History as CSV: https://ismarketup.com/api/climate/history.csv

## Credit

The index may be reused freely with the credit "Source: IsMarketUp Climate" and a link to ismarketup.com. Each API response carries that line in its `attribution` field.

The method and the public track record are on the [IsMarketUp](https://ismarketup.com/climate) index page.

## License

The code in this repository is under the MIT license. The index data comes from IsMarketUp and is free to reuse with credit.

Every radio signal in the UK, from a few kilohertz to hundreds of gigahertz, uses a slice of spectrum set aside for it in the UK Frequency Allocation Table. This is that table as data: 582 frequency bands from 8.3 kHz to 450 GHz, the 1,522 allocations of those bands to services such as mobile, broadcasting, radar, satellites and radio astronomy, and the 555 footnotes that add conditions and exceptions. Ofcom keeps the table in line with the international Radio Regulations of the ITU.

## What stands out

- **Most spectrum is shared.** Of the 578 bands with a primary service, 386 (two-thirds) have two or more, and five bands have six.
- **Fixed links and mobile lead below 6 GHz.** Counting the width of every band below 6 GHz where a service has primary status, fixed links (point-to-point radio) have about 2,800 MHz and mobile about 2,500 MHz, plus 850 MHz more as "mobile except aeronautical mobile". Satellite links (fixed-satellite) and radar (radiolocation) come next, with about 1,300 MHz each.
- **The fine print is long.** Allocations carry nearly 6,000 footnote references to 555 footnotes: 390 from the ITU Radio Regulations and 165 specific to the UK.

## Data

- `data/allocations.csv`: one row per band and service, with the band edges in hertz and in readable form, the service and whether it is primary or secondary. A band shared by three services has three rows.
- `data/footnotes.csv`: the footnotes, ITU (numbered 5.xxx) and UK (UKxx), with their text.
- `data/allocation-footnotes.csv`: which footnotes apply to which allocation.

A **primary** service has first call on a band. A **secondary** service may use it but must not cause harmful interference to primary services and cannot claim protection from them.

## Method

- Ofcom's interactive table at static.ofcom.org.uk loads its data from one JSON file; we convert it to three tables without changing values. Band edges are rounded to whole hertz (the file has float noise such as 8175000000.000001).
- Service names are as Ofcom gives them, including variants such as "Mobile except aeronautical mobile" and "Mobile except aeronautical mobile (R)", and one in capitals.
- 32 footnotes have no text in Ofcom's file (one listed only as "5"); they are kept with empty text. One duplicate footnote link is dropped.
- The chart counts each band once for each of its primary services, so the totals add up to more than 6 GHz.

## Source and licence

Ofcom, [UK Frequency Allocation Table](https://www.ofcom.org.uk/spectrum/information/uk-fat), data file behind the [interactive table](https://static.ofcom.org.uk/static/spectrum/fat.html) ([fatMapping.json](https://static.ofcom.org.uk/static/spectrum/data/fatMapping.json), dated 21 July 2026), retrieved 12 December 2026; checksum in `archive/PROVENANCE.md`.

Licence: Ofcom publishes the file with this notice, which we keep as it requires: "Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the 'Software'), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: A copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED 'AS IS', WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.   This paragraph applies to the maximum extent permitted by applicable law. This Software comprises third party components and your use of those third party components is subject to any terms applicable by that third party." We label the converted tables CC-BY-4.0, which matches those terms: reuse freely, crediting Ofcom.

This is a frozen snapshot of the July 2026 table. Ofcom updates the table as spectrum decisions are made; for regulatory use, check Ofcom's current version.

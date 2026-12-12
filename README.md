The UK Frequency Allocation Table sets out which radio services each slice of the spectrum, from a few kilohertz to hundreds of gigahertz, is allocated to. This is that table as data: 582 frequency bands from 8.3 kHz to 450 GHz, the 1,522 allocations of those bands to services such as mobile, broadcasting, radar, satellites and radio astronomy, and the 555 footnotes that add conditions and exceptions. Ofcom keeps the table in line with the international Radio Regulations of the ITU.

## What stands out

- **Most spectrum is shared.** Of the 578 bands with a primary service, 386 (two-thirds) have two or more, and five bands have six.
- **Fixed links and mobile lead below 6 GHz.** Adding up the width of every band below 6 GHz where a service has a primary allocation, fixed links (point-to-point radio) have about 2,800 MHz and mobile about 2,500 MHz, plus 850 MHz more as "mobile except aeronautical mobile". Satellite links (fixed-satellite) and radar (radiolocation) come next, with about 1,300 MHz each.
- **The fine print is long.** Allocations carry nearly 6,000 footnote references to 555 footnotes: 385 from the ITU Radio Regulations, 165 specific to the UK, one European and four Ofcom leaves unlabelled.

## Data

- `data/allocations.csv`: one row per allocation entry in Ofcom's table, with the band edges in hertz and in readable form, the service and whether it is primary or secondary. A band shared by three services has three rows; two band-and-service pairs appear twice, as in Ofcom's file.
- `data/footnotes.csv`: the footnotes with their text and origin: ITU Radio Regulations (numbered 5.xxx), UK (UKxx), European (EU19) or unclassified (four identifiers such as 295A that follow neither pattern).
- `data/allocation-footnotes.csv`: which footnotes apply to which allocation.

A **primary** service has priority in a band. A **secondary** service may use it but must not cause harmful interference to primary services and cannot claim protection from them.

## Method

- Ofcom's interactive table at static.ofcom.org.uk loads its data from one JSON file; we convert it to three tables without changing values. Band edges are rounded to whole hertz (the file has float noise such as 8175000000.000001); the readable edges are exact.
- Service names are as Ofcom gives them, including variants such as "Mobile except aeronautical mobile" and "Mobile except aeronautical mobile (R)", and one in capitals.
- 32 footnotes have no text in Ofcom's file (one listed only as "5"); they are kept with empty text. One duplicate footnote link is dropped.
- The chart adds up the width of each primary allocation entry below 6 GHz by service, so shared bands count once for each service and the totals add up to more than 6 GHz. Allocations show what a band may be used for, not how busy it is, and Ofcom notes the table does not list every authorised use.

## Source and licence

Ofcom, [UK Frequency Allocation Table](https://www.ofcom.org.uk/spectrum/information/uk-fat), data file behind the [interactive table](https://static.ofcom.org.uk/static/spectrum/fat.html) ([fatMapping.json](https://static.ofcom.org.uk/static/spectrum/data/fatMapping.json), dated 21 July 2026), retrieved 12 December 2026; checksum in `archive/PROVENANCE.md`.

Licence: Ofcom publishes the file with this notice, which must be kept with copies: "Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the 'Software'), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: A copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED 'AS IS', WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.   This paragraph applies to the maximum extent permitted by applicable law. This Software comprises third party components and your use of those third party components is subject to any terms applicable by that third party." The notice allows use, copying, modification, publication, distribution and sublicensing on that condition. We keep it here and in `archive/fatMapping.json`, and label our converted tables CC-BY-4.0: credit Ofcom and keep the notice above.

This is a frozen snapshot of the July 2026 table. Ofcom updates the table as spectrum decisions are made; for regulatory use, check Ofcom's current version.

# FightterDatabase

An open, community-maintained archive of combat sports events, athletes, and bout results. The first edition covers historical UFC MMA bouts and professional submission grappling, including ADCC, Polaris, and UFC BJJ.

## Data

| File | Contents |
| --- | --- |
| [catalog/fighters.csv](catalog/fighters.csv) | Public athlete name, sport, stable ID, and source link |
| [catalog/events.csv](catalog/events.csv) | Event name, local calendar date, location, promotion, and source link |
| [catalog/bouts.csv](catalog/bouts.csv) | Participants, division, result, finish details, and source link |

The initial UFC coverage runs from February 2013 to October 2026. The grappling coverage spans 1998–2026 and has gaps. Event start times, scheduled rounds, and unknown outcomes are left blank when the source does not establish them. The record of an athlete only reflects this catalog's coverage. The same athlete may have separate records across source collections until an identity is confirmed.

Stable versions can be read from a commit on the protected `main` branch or downloaded from [Releases](https://github.com/kkkkuuurro/FightterDatabase/releases). The importer in Fightter reads the CSVs from an approved commit.

## Contribute

Anyone can [open a correction or addition request](https://github.com/kkkkuuurro/FightterDatabase/issues/new) or submit a pull request. Include the source URL and the relevant event or bout ID. For the CSV schema and review process, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licenses

The data is [CC BY 4.0](DATA-LICENSE.md), with [credits and pinned upstream versions](SOURCES.md). Code is [MIT](LICENSE).

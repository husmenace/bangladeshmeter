# Bangladesh 2051 — Economic Progress Tracker

A web application that tracks and updates year-by-year progress indices toward Bangladesh becoming a high-income economy by **2051**.

## Setup & Usage

- **Overview:** Displays annual index updates, historical baselines, and multi-decade trajectories toward 2051 targets.
- **Installation:** Clone the repository, install dependencies, and configure `.env.local` for local or remote data feeds.
- **Running:** Start the development server locally or build a production bundle.
- **Data Caveats:** Label nominal vs. PPP metrics and record `vintage_date` stamps when upstream agencies revise prior years.

## Navigation

- **Data & Schemas:** `data/` (seed snapshots, indicator definitions, target thresholds)
- **App Code:** `src/` (charts, KPI cards, projection math, validators, routes)
- **Verification:** `tests/` (unit and schema validation checks)
- **Issues & PRs:** Track source-diff bugs, methodology updates, and new index proposals via GitHub Issues/PRs.

## Governance

- **Contributing:** Branch from `main`, add validation tests for new indices or formulas, and cite upstream sources in pull requests.
- **License:** Add your chosen code and data licenses (for example, MIT for code and CC-BY-4.0 for documentation/datasets).

## Typical Sections

1. Title and one-sentence overview
2. Key features or screenshots
3. Quickstart / installation
4. Configuration or data sources
5. Folder structure and roadmap
6. Contributing and license

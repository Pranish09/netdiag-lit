# NetDiag Lite

A beginner-friendly, cross-platform Python command-line tool for diagnosing common network connectivity issues.

## Features
- DNS hostname resolution
- TCP connectivity checks for a chosen host and port
- Connection timing measurements
- Optional local JSON reports
- No third-party runtime dependencies
- Unit tests and GitHub Actions CI

## Requirements
Python 3.10 or newer.

## Install
```bash
git clone https://github.com/Pranish09/netdiag-lit.git
cd netdiag-lit
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install:
```bash
python -m pip install -e .
```

## Usage
```bash
netdiag
netdiag --host example.com
netdiag --host example.com --port 443
netdiag --host example.com --port 443 --json-report report.json
```

Or run without installing the command:
```bash
python -m netdiag_lite --host example.com
```

## Safety and privacy
NetDiag Lite performs only the checks you request. It does not scan networks, enumerate devices, exploit services, or send reports anywhere. JSON reports are saved locally only when you specify a path. Test only systems and services you own or are authorised to assess. Firewalls and rate limits can affect results.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Contributing
Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap
- Optional traceroute support
- Configurable DNS server
- CSV report export
- Interactive mode
- Additional platform-specific diagnostics

## License
MIT. See [LICENSE](LICENSE).

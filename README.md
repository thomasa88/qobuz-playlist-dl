# Qobuz playlist track list downloader

Quick code to download a user's playlists from Qobuz as JSON. It does
NOT download the audio.

It is written on top of qobuz-dl and qopy.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Copy `config.sample.py` to `config.py` and fill in the details.

```bash
source venv/bin/activate # If not already done
python3 qclient.py
```

The output will be written to `output/playlists.json`.

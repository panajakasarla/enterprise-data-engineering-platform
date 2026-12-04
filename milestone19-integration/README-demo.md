# Portfolio quick start

From `milestone19-integration`, with Python 3.11+ and no third-party dependencies:

```sh
python demo.py
python -m unittest discover -v
```

The smoke demo creates synthetic CSV and contract files in a temporary directory, publishes a valid batch through the secure runner, then rejects a duplicate ID batch and verifies that the previous output is unchanged. It prints only operational metadata and cleans up temporary files. A failed assertion exits nonzero. This is a local filesystem demonstration, not cloud deployment or proof of remote CI. The demo uses a 15-second timeout per publication.

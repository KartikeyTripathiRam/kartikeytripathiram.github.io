# मंद-मंद मुस्काते भोले

Website for the Hindi poetry book "मंद-मंद मुस्काते भोले" by Kartikey Tripathi 'Ram'.
The site shows one new poem from the book each day.

## How the site works

- `index.html` is the full site. It reads `data/released.json` and `data/book.json`.
- `data/released.json` contains only the poems that are released.
- `queue.enc` contains all 209 poems of the book. The file is encrypted (AES-256, PBKDF2). Nobody can read it without the key.
- `.github/workflows/daily-poem.yml` runs every day at 00:05 India time. It decrypts the queue, adds the next poem to `data/released.json`, writes the share page `kavita/NNN.html` and commits the change.
- All fonts are in `assets/fonts` (SIL Open Font License). The site loads no third-party code.

## Setup

1. Make the repository public.
2. Go to **Settings > Pages**. Set **Source** to "Deploy from a branch", branch `main`, folder `/ (root)`.
3. Go to **Settings > Secrets and variables > Actions**. Add a repository secret with the name `POEM_KEY`. Use the key that you got privately. Do not put the key in a file, commit or issue.
4. Go to **Actions > Daily poem**. Click **Run workflow** one time to make sure that it works.

## Release a poem manually

1. Go to **Actions > Daily poem**.
2. Click **Run workflow**.

The workflow releases a maximum of one poem for each day. If a poem is already released today, the workflow does nothing.

## Change a poem

1. Decrypt the queue:
   `openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -pass env:POEM_KEY -in queue.enc -out queue.json`
2. Edit `queue.json`. If the poem is already released, also edit it in `data/released.json`.
3. Encrypt the queue again:
   `openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt -pass env:POEM_KEY -in queue.json -out queue.enc`
4. Delete `queue.json`. Do not commit it.

## Site address

The share pages and preview tags use `https://kartikeytripathiram.github.io`. If the address changes, set the `SITE_URL` variable for `scripts/release.py` and change the `og:` tags in `index.html`.

## License

All rights reserved. See [LICENSE](LICENSE).

- Do not copy, publish, sell or adapt the poems, the book, the images or the code without written permission from the poet.
- Do not use any content of this repository to train AI (artificial intelligence) systems.
- The fonts in `assets/fonts` have their own license: SIL OFL (Open Font License) 1.1.

© 2026 Kartikey Tripathi 'Ram'.

# Rook plugins

Plugins for [Rook](https://github.com/Bake-Ware/rook), each in a folder of its own that a hub can add or leave
out. Rook itself needs none of them.

| Plugin | What it does |
|---|---|
| [`browser-ext`](plugins/browser-ext) | Agents act in a Chrome you already use, with your profile and sign-ins, through the Rook browser extension, until you press Stop. |
| [`cameras`](plugins/cameras) | What every camera shares, whatever its make: ask a question about a picture or a recording, find which room somebody is in, speak or ask there. Footage stays at home. |
| [`cast`](plugins/cast) | Google Cast speakers (Google Home, Nest, Chromecast) as devices: speak on one, set its volume, play, pause and stop. |
| [`inventory`](plugins/inventory) | Counts of things on hand, such as the pantry, parts and filament: location, expiry, low stock, who is using it, and the history of every change. Has a page under Work. |
| [`library`](plugins/library) | A place to keep and find works of any kind, such as writing, images, CAD, audio and film, with every version kept. |
| [`lucky`](plugins/lucky) | Lucky, a talking desk cat for children, as a device: say something in his voice, find him, play a song, set his volume. |
| [`ring`](plugins/ring) | Ring doorbells and cameras as devices: pictures, live view, events, recordings and speech out, through a small bridge program on a machine at home. Goes with the cameras plugin. |
| [`scripts`](plugins/scripts) | The script shelf: each machine's helper scripts in one local git repository, listed and saved by agents and run in place. |

[docs/plugins.md](docs/plugins.md) says what each one serves. The house agent is a repository of its own,
[Rookie](https://github.com/Bake-Ware/rookie).

## Adding one to a hub

An agent finds and adds one through the hub, which looks here by default:

```
call worker=hub cap=plugin.search args={text: "inventory"}
call worker=hub cap=plugin.install args={url: "https://github.com/Bake-Ware/rook-plugins", folder: "plugins/inventory"}
```

The search gives the second call's args. On a hub from before `plugin.search`, install from a checkout of this
repository on the hub's machine: `plugin.install {path: "<checkout>/plugins/inventory"}`.

Installing a plugin again replaces it at once with the version here; its records and settings stay.

## Your own plugins

A hub looks in a list of repositories, and you can add yours: Settings > Plugins on the hub's site, or the hub
setting `plugin_repos`. A repository needs no index, only a folder for each plugin, at its top or under
`plugins/`, with a `plugin.json` that says its `name`, `version` and `description`. A repository of one plugin
has `plugin.json` at its top. The format is in Rook's
[docs/plugins.md](https://github.com/Bake-Ware/rook/blob/main/docs/plugins.md).

## Tests

The tests start real Rook hubs and use Rook's own test helpers, so they need a Rook checkout and its
`requirements.txt`:

```
ROOK_CHECKOUT=/path/to/rook pytest
```

Without ROOK_CHECKOUT they look for a `rook` folder beside this one. The tests of the Ring bridge also need Node,
ffmpeg and the bridge's packages (plugins/ring/README.md), and are skipped without them.

## History

These plugins were built inside Rook until 28 December 2026 and came here with their history. A pull request
numbered `Bake-Ware/rook#...` in a commit is Rook's.

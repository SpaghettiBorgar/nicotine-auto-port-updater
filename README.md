# Nicotine Plus Auto Port Updater

This plugin periodically reads a file to update the listening port of Nicotine+, useful for external port forwarding solutions.

## Installation / Usage
Simply clone this repository into the `plugins` directory of your Nicotine+ configuration, restart, and enable it in the settings.

In the plugin settings, choose the file where the port number will be written in, and the desired polling interval.

The file should contain just the port number and nothing else.

A file location can be initially preset using the `PORT_FORWARD_FILE` environment variable (do that in case that the file doesn't exist yet and you can't choose it in the file picker).
Otherwise, the location defaults to `/ports/port1`.

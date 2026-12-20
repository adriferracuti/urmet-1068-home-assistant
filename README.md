# Urmet 1068 SIA for Home Assistant

Custom Home Assistant integration for Urmet 1068 alarm panels that report ADM-CID over SIA DC-09. It accepts Urmet's `L...R...` route ordering and maps the Contact ID partition to the corresponding Home Assistant zone.

## Install with HACS

1. In HACS, open **Integrations** and choose **Custom repositories**.
2. Add this repository URL and select **Integration**.
3. Install **Urmet 1068 SIA** and restart Home Assistant.
4. Add the integration from **Settings → Devices & services**.
5. Set the TCP port to the port configured on the alarm communicator, the account ID, and the number of partitions.

The integration uses the SIA protocol implementation from `pysiaalarm` and keeps the same configuration flow and entities as Home Assistant's SIA integration. It does not configure the Urmet communicator or change its reporting settings.

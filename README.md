# DHCP Lease Conflict Audit

Created and owned by Shoukhin.

Detect overlapping active DHCP leases assigned to different client identities.

## Usage

Python 3.10+; standard library only. Save this synthetic input as input.json:

```json
{
  "as_of": 10,
  "leases": [
    {
      "client": "a",
      "address": "192.0.2.2",
      "start": 0,
      "end": 20
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

Exit 0 means the supplied inventory passed, 1 means findings, and 2 means invalid input.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | As-of epoch seconds and IPv4 lease observations with client, address, start and end. |
| Output | Active lease count, conflicting addresses and clients, aggregate gate. |
| Limitations | Offline inventory only; overlapping supplied leases are not proof of live address conflicts. Client labels must be synthetic or authorized. |

Use synthetic or authorized inputs. Review source and examples before integration. No execution permission or external search ranking is implied.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Dhcp #Ipam #Networking #ConfigurationAudit #NetworkSecurity #Python #UnlimitedbdLabs #Automation #OpenSource #OfflineTools

## License
MIT. See LICENSE.

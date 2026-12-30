# Security policy

## Reporting a vulnerability

Please report suspected vulnerabilities privately. Keep sensitive details out of
public issues, discussions, pull requests and CI logs.

Use the repository's **Security** tab and select **Report a vulnerability** when
available. If you cannot use that option, email the lead maintainer, Massimo
Cimmino, at [massimo.cimmino@polymtl.ca](mailto:massimo.cimmino@polymtl.ca) with
the subject `[Geothermcore security]`. If the information is sensitive, use the
first email to arrange a suitable channel for sharing details.

Include what you know about the following points.

- The affected component and Geothermcore version or Git commit.
- The operating system, Python version and relevant dependencies.
- The conditions under which the problem occurs and its potential impact.
- A minimal example using synthetic data, if you can provide one safely.

Remove credentials, personal information and confidential data. Please use only
systems and data you are authorized to test.

## What to report

Report concerns that could compromise the confidentiality, integrity or
availability of the software, its users or its development and release
infrastructure. Examples include unintended code execution when processing
input, disclosure of credentials and tampering with distributed packages.

For an ordinary numerical discrepancy or an error in a scientific formulation,
open a GitHub issue with a reproducible example. If the problem may also have
security implications, report it privately first.

## Supported versions

Geothermcore is in early development. The current development branch (`main`) is
the focus of security fixes. The project does not currently maintain older
release branches. Reports about earlier revisions are welcome when the issue may
still be present.

## Response and disclosure

The maintainer will acknowledge the report, assess its impact and follow up
privately with the reporter. If the issue is confirmed, the maintainer will
coordinate a fix and discuss disclosure timing with the reporter. When users
need to take action, the project will publish guidance identifying affected
versions, available fixes and any mitigations.

Please allow time for assessment and coordination before publishing details. Let
the maintainer know whether and how you would like to be credited.

## PPG MSDS Tool

A command-line tool for downloading publicly available product documentation (safety data sheets) from PPG's public web endpoints.

## Disclaimer & Legal Notice

* **No Affiliation:** This project is an independent, unofficial tool and is not affiliated with, endorsed by, or sponsored by PPG. All product names, trademarks, and brand names are the property of their respective owners.
* 
* **Third-Party Content:** This repository contains only the scraper source code—no downloaded documents or company files are included or redistributed here. All retrieved documents remain the copyright and property of PPG.
* 
* **User Responsibility:** This tool is provided for educational, research, and personal reference purposes. By using this software, you agree that you are solely responsible for reviewing and complying with PPG's Terms of Service, `robots.txt` policies, rate limits, and applicable copyright laws in your jurisdiction.
* **Provided "As Is":** As stated in the `LICENSE` file, this software is provided "as is", without warranty of any kind. The author assumes no liability for how the software is used or for any changes to the target website that may break functionality.

## Features

* Fetches publicly accessible document links from standard customer-facing endpoints.
* Includes built-in request delays to avoid overloading the target server.
* Saves downloaded files locally



## Installation & Usage

clone the repo, make a virtual enviroment, install selenium, and run.

it expects a cleaned list of SKU's separated by a comma in order to work. These are not provided since they do not belong to me, if you need the tool you probably have access to them already.

if so you can use the cleaner script in this repo to prepare the csv, then just copy paste the contents of the resulting txt file into the terminal when prompted.


## License

The source code in this repository is licensed under the **MIT License**—see the [LICENSE](LICENSE) file for details.


TLDR;
DISCLAIMER: this script gathers publicly accessible information in a non-disruptive way to the official server. At no point does this program retrieve private information. it uses the same endpoint as the public implementation with no authentication nor authorization needed.
I am not affiliated to PPG or any of their vendors, this is simply provided to smoothen administrative operations for people in the same position and situation I used to be back when this was originally written.

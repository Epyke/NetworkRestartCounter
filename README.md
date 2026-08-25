# Network Restart Counter

A simple Python program I built to diagnose a home network issue.

I noticed my router was taking roughly an hour to restore internet access after a power outage. Resetting and rebooting didn't help, it still took about the same amount of time, though I couldn't measure it accurately.

I contacted my ISP, and a few days later they told me the issue was resolved. To verify their fix, I quickly wrote this script to track exactly how long the router takes to reconnect after a reboot. Surprisingly, the issue was fixed it took just 7min and 14s :)

Only tested with a LAN connection, but in theory it can work with WLAN if your device automatically connects to your local access point once the router powers back on.

![image.png](./result.png)

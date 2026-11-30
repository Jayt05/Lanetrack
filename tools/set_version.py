#!/usr/bin/env python3
"""Set the LaneTrack version everywhere: VERSION file, the app menu, and Xcode.

Usage:  python3 tools/set_version.py 1.2 7      (version, iOS build number)
Android picks the version up from the VERSION file when GitHub builds the APK.
"""
import re, sys
ver, build = sys.argv[1], sys.argv[2]
open('VERSION', 'w').write(ver + '\n')
p = 'index.html'; s = open(p).read()
s = re.sub(r"const APP_VERSION='[^']*';", f"const APP_VERSION='{ver}';", s); open(p, 'w').write(s)
p = 'ios/App/App.xcodeproj/project.pbxproj'; s = open(p).read()
s = re.sub(r'MARKETING_VERSION = [^;]*;', f'MARKETING_VERSION = {ver};', s)
s = re.sub(r'CURRENT_PROJECT_VERSION = [^;]*;', f'CURRENT_PROJECT_VERSION = {build};', s); open(p, 'w').write(s)
print(f'LaneTrack v{ver} (iOS build {build})')

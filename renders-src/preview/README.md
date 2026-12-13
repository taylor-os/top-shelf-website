How the private preview is made (these ran from a session scratch folder, so fix the folder paths first).
1. restage_site.py, called by stage2.py: copies the built site, switches off form sending, drops chat, booking and analytics.
2. slim.py: fits the preview's 512-file limit. Then drop the unused assets/icons.
3. stagetest.py: serves the copy and clicks through it.
Publish with publish_files, 256 files a call at most, pictures first.

import sys
css=open(sys.argv[1]).read()
for f in sys.argv[2:]:
    s=open(f).read()
    if 'id="dec14"' in s: s=s.split('<style id="dec14">')[0]+s.split('</style>',s.count('</style>'))[-1] if False else s
    s=s.replace('</head>',css+'</head>',1)
    open(f,'w').write(s);print('injected',f)

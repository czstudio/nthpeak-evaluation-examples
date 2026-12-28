for fs,samples in [(64,64),(64,128),(128,64),(128,128)]:
    for pad in (1,2):
        n = samples*pad
        print(fs,samples,pad,'bin width',fs/n,'Hz',
              'raw index works',fs==n)

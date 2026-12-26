with (
    open('file1.txt', 'r') as f, 
    open('file2.txt', 'r') as f
):
    # Process the files
    content1 = f.read()
    content2 = f.read()
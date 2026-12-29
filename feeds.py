import html 
import re 

from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode 

def clean(text):
    text = re.sub(r'<[^>]*>', ' ', text) # 去掉 HTML 标签
    text = html.unescape(text) # 将 HTML 实体转换成正常字符
    words = text.split()
    text = ' '.join(words)

    return text 

def canonical(url):
    # Scheme 协议 eg: https
    # Netloc 网络位置，可能包含端口等信息 eg: OpenAI.com 
    # Path 资源路径 eg: /news/agent/
    # Query 查询参数 eg: id=123&utm_source=twitter
    # Fragment 页面内部定位 eg: intro
    p = urlsplit(url.strip()) 

    if p.scheme not in ('http', 'https') or not p.hostname:
        return ''
    
    query = [
        (k, v)
        for k, v in parse_qsl(p.query)
        if not k.lower().startswith(('utm_', 'fbclid'))
    ]
    
    return urlunsplit(
        # urlencode() 将[(k, v), ...] 列表重新拼成 key=value&key=value 的查询字符串
        (p.scheme, p.netloc.lower(), p.path.rstrip('/') or '/', urlencode(query), '')         
    )

if __name__ == "__main__":
    text = """
        <p>OpenAI   releases</p>
        <b>GPT</b> &amp; new AI tools.
    """

    print("===== Text Cleaning =====")
    print(clean(text))

    urls = [
        "https://OpenAI.com/news/agent/?utm_source=twitter",
        "https://openai.com/news/agent/?utm_source=google",
        "https://openai.com/news/agent/#intro",
        "https://openai.com/news/agent/?id=123&utm_source=google",
        "https://openai.com/",
        "ftp://example.com/file"
    ]

    print("\n===== URL Canonicalization =====")

    for url in urls:
        print("Original:", url)
        print("Canonical:", canonical(url))
        print()

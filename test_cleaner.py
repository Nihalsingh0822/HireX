from ai.prompt import extract_ai  # update with your actual filename

sample_text = """
ownership, customer-centricity, integrity and the passion to constantly challenge the status quo.</div>
<div>&nbsp;</div>
<div>Are you as passionate about defying conventions and creating something extraordinary as we are? Let’s chat.</div>
<div>&nbsp;</div>
<div><strong>Our Vision</strong></div>
<div>Every individual deserves the knowledge, tools, and confidence to make informed financial decisions. At Groww, we are making sure every Indian feels empowered to do so through a cutting-edge multi-product platform offering a variety of financial services. Our long-term vision is to become the trusted financial partner for millions of Indians.</div>
<div>&nbsp;</div>
<div><strong>Our Values</strong></div>
<div>Our culture enables us to be what we are — India’s fastest-growing financial services company. It fosters an environment where collaboration, transparency, and open communication take center-stage and hierarchies fade away. There is space for every individual to be themselves and feel motivated to bring their best to the table, as well as craft a promising career for themselves.</div>
<div>The values that form our foundation are:</div>
<ul>
<li>Radical customer centricity</li>
<li>Ownership-driven culture</li>
<li>Keeping everything simple</li>
<li>Long-term thinking</li>
<li>Complete transparency</li>
</ul>
<p><strong>About the Role&nbsp;</strong></p>
<p>We’re looking for a Finance Content Writer Intern who is curious about money, investing, and how finance works in real life. The role is ideal for someone passionate about personal finance, investing, and simplifying complex financial concepts for users.&nbsp;&nbsp;</p>
<p>You’ll work closely with the content and marketing teams to create engaging, accurate, and user-friendly SEO-optimised finance content across our website.&nbsp;</p>
<p><strong>Key Responsibilities </strong>&nbsp;</p>
<ul>
<li>Research and write content on finance topics such as IPO news, mutual funds, stocks, taxation, etc.&nbsp;&nbsp;</li>
<li>Edit, proofread, and update existing content for accuracy and clarity&nbsp;</li>
<li>Assist in creating SEO-optimized content for blogs&nbsp;</li>
<li>Stay updated with market trends, financial news, and regulatory changes&nbsp;</li>
</ul>
<p><strong>Requirements&nbsp;</strong></p>
<ul>
<li>Basic understanding of finance, economics, or commerce&nbsp;</li>
<li>Strong writing and communication skills in English&nbsp;</li>
<li>Ability to explain concepts in a simple, engaging manner&nbsp;</li>
<li>Curiosity to learn about financial markets and personal finance&nbsp;</li>
<li>Attention to detail and fact-checking mindset&nbsp;</li>
<li>Familiarity with content writing or blogging (brownie points for published samples)&nbsp;</li>
</ul>
<p><strong>What You’ll Gain&nbsp;</strong></p>
<ul>
<li>Hands-on experience in finance content writing&nbsp;</li>
<li>Exposure to fintech and financial markets&nbsp;</li>
<li>Mentorship from experienced content and finance professionals&nbsp;</li>
<li>Opportunity to convert to a full-time role based on performance</li>
</ul>
"""

result = extract_ai(sample_text)

print("FINAL OUTPUT:")
print(result)
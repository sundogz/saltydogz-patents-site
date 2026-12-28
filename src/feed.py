"""The product list Google Shopping, Pinterest and Facebook read (site/feed.xml), one entry per print.
The price and shipping must match what the print's own page shows first, or Google turns the item down.
The descriptions were written with AI, and Google asks shops to say so: that is structured_description."""
from xml.sax.saxutils import escape as x
def write(path,shop,home,items,ship):
    o=['<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel>',f'<title>{x(shop)}</title><link>{home}</link><description>{x(shop)} prints</description>']
    for i in items:
        assert len(i['id'])<=50 and len(i['title'])<=150 and i['description'],i
        o.append(f"<item><g:id>{x(i['id'])}</g:id><g:title>{x(i['title'])}</g:title><g:description>{x(i['description'])}</g:description><g:structured_description><g:digital_source_type>trained_algorithmic_media</g:digital_source_type><g:content>{x(i['description'])}</g:content></g:structured_description>"
          f"<g:link>{x(i['link'])}</g:link><g:image_link>{x(i['image'])}</g:image_link><g:availability>in_stock</g:availability><g:condition>new</g:condition><g:price>{i['price']:.2f} USD</g:price><g:brand>{x(shop)}</g:brand><g:identifier_exists>no</g:identifier_exists><g:google_product_category>500044</g:google_product_category><g:product_type>{x(i['type'])}</g:product_type><g:size>{i['size']} in</g:size>"
          f"<g:shipping><g:country>US</g:country><g:price>{ship:.2f} USD</g:price><g:min_handling_time>2</g:min_handling_time><g:max_handling_time>7</g:max_handling_time><g:min_transit_time>2</g:min_transit_time><g:max_transit_time>5</g:max_transit_time></g:shipping></item>")
    open(path,'w').write('\n'.join(o)+'\n</channel></rss>\n');print('feed',len(items))
def offer(price,url,ship):
    q=lambda a,b:{"@type":"QuantitativeValue","minValue":a,"maxValue":b,"unitCode":"DAY"}
    return {"@type":"Offer","priceCurrency":"USD","price":f"{price:.2f}","availability":"https://schema.org/InStock","itemCondition":"https://schema.org/NewCondition","url":url,
      "shippingDetails":{"@type":"OfferShippingDetails","shippingRate":{"@type":"MonetaryAmount","value":f"{ship:.2f}","currency":"USD"},"shippingDestination":{"@type":"DefinedRegion","addressCountry":"US"},"deliveryTime":{"@type":"ShippingDeliveryTime","handlingTime":q(2,7),"transitTime":q(2,5)}},
      "hasMerchantReturnPolicy":{"@type":"MerchantReturnPolicy","applicableCountry":"US","returnPolicyCategory":"https://schema.org/MerchantReturnNotPermitted"}}

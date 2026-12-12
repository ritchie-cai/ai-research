---
title: "New Chip Alert: The ESP8266 WiFi Module (It’s $5)"
author: "Brian Benchoff"
date: "2014-08-26"
type: "blog"
source: "https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/"
domain: "05-tech-industry"
language: "en"
retrieved: "2026-12-07"
---

# New Chip Alert: The ESP8266 WiFi Module (It’s $5)

*Brian Benchoff · 2014-08-26 · [原文](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/)*

[145 Comments](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comments)

- by:

[August 26, 2014](https://hackaday.com/2014/08/26/)

- [](https://www.facebook.com/sharer/sharer.php?u=https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/)
- [](https://twitter.com/intent/tweet?text=New%20Chip%20Alert:%20The%20ESP8266%20WiFi%20Module%20(It’s%20$5)%20via%20@hackaday&url=https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/)
- [](https://news.ycombinator.com/submitlink?u=https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/&t=New%20Chip%20Alert:%20The%20ESP8266%20WiFi%20Module%20(It’s%20$5))
- [](https://www.reddit.com/submit?url=https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/)

![](https://hackaday.com/wp-content/uploads/2014/08/newchip.png?w=620)

Every so often we run across something in the Hackaday tip line that sends us scurrying to Google, trying to source a component, part, or assembly. [The ESP8266 WiFi module](http://www.seeedstudio.com/depot/WiFi-Serial-Transceiver-Module-w-ESP8266-p-1994.html) is the latest, made interesting because it pretty much doesn’t exist outside China.

Why is it cool? It’s a WiFi module with an SOC, making it somewhat similar to [TI’s CC300](http://hackaday.com/2013/01/12/finally-ti-is-producing-simple-cheap-wifi-modules/) in conception (A.K.A. the thing that makes the [Spark Core](https://www.spark.io/) so appealing), in that a microcontroller on the module takes care of all the WiFi, TCP/IP stack, and the overhead found in an 802.11 network. It’s addressable over SPI and UART, making this an exceptionally easy choice for anyone wanting to build an Internet of Things thing; you can simply connect any microcontroller to this module and start pushing data up to the Internet. Oh, it’s also being sold for $5 in quantity one. Yes, for five dollars you can blink a LED from the Internet. That’s about half the price as the CC3000 itself, and a quarter of the price if you were to build a CC3000 breakout board.

*There’s a catch, right, there’s always a catch.* Yep. About two hours after this post is published it will be the number one English language Google result for “ESP8266.” As far as the English-speaking world is concerned, there is absolutely nothing to be found anywhere on the Internet on this module.

Seeed Studio recently sold a few of these modules for $7 and [has some documentation](http://www.seeedstudio.com/depot/WiFi-Serial-Transceiver-Module-w-ESP8266-p-1994.html), including a full datasheet and an AT command set. All the documentation is in Chinese. There’s also an “ESP8266 IoT SDK”, but from a quick glance at the code, this appears to be an SDK for the SOC on the module, not a simple way to connect the module to a microcontroller.

Anyone wanting to grab one of these modules can do so on Ali Express. Anyone wanting to *do* something with one of these modules will have a much more difficult time, most likely poking and prodding bits randomly with the help of Google translate. Should someone, or even a group of people, want to take up the task of creating a translation of the datasheet and possibly a library, we [have a pretty collaborative project hosting site where you can do that](http://hackaday.io/). You may organize in the comments below; we’ll also be taking bets as to when a product using the ESP8266 will be found on Kickstarter. My guess is under a month.

**EDIT: [Here’s a translation of the datasheet and AT command set](https://nurdspace.nl/ESP8266).**

**Edit two: [bafeigum] [is writing a library](http://hackaday.io/project/2879-ESP8266-WiFi-Module-Library) go help him out.**

Thanks [Liam] for the tip.

- [*![](https://hackaday.com/wp-content/themes/hackaday-2/img/share_face.png)*](https://www.facebook.com/sharer/sharer.php?u=https%3A%2F%2Fhackaday.com%2F2014%2F08%2F26%2Fnew-chip-alert-the-esp8266-wifi-module-its-5%2F)
- [*![](https://hackaday.com/wp-content/themes/hackaday-2/img/share_twitter.png)*](https://twitter.com/intent/tweet?text=New%20Chip%20Alert:%20The%20ESP8266%20WiFi%20Module%20(It’s%20$5)%20via%20@hackaday&url=https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/)
- [*![](https://hackaday.com/wp-content/themes/hackaday-2/img/share_in.png)*](https://www.linkedin.com/shareArticle?url=https%3A%2F%2Fhackaday.com%2F2014%2F08%2F26%2Fnew-chip-alert-the-esp8266-wifi-module-its-5%2F)
- [*![](https://hackaday.com/wp-content/themes/hackaday-2/img/share_mail1.png)*](mailto:?subject=New+Chip+Alert%3A+The+ESP8266+WiFi+Module+%28It%E2%80%99s+%245%29 | Hackaday&body=https%3A%2F%2Fhackaday.com%2F2014%2F08%2F26%2Fnew-chip-alert-the-esp8266-wifi-module-its-5%2F)

Posted in [hardware](https://hackaday.com/category/hardware/), [Wireless Hacks](https://hackaday.com/category/wireless-hacks/)Tagged [ESP8266](https://hackaday.com/tag/esp8266/), [radio module](https://hackaday.com/tag/radio-module/), [Seeed](https://hackaday.com/tag/seeed/), [wifi](https://hackaday.com/tag/wifi/), [Wifi module](https://hackaday.com/tag/wifi-module/)

## 145 thoughts on “New Chip Alert: The ESP8266 WiFi Module (It’s $5)”

1. **Telek** says:

   [August 26, 2014 at 4:57 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755617)

   I would suspect with this sort of deal by the time you receive delivery someone will have translated the documentation :-D

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755617#respond)

   1. **Richard J** says:

      [August 28, 2014 at 10:11 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1761673)

      Yes documentation and support will be a big issue, already a web community for the IC is emerging esp8266.com

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1761673#respond)
2. **J** says:

   [August 26, 2014 at 5:08 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755640)

   Ordered 2 from Ali Express for $10!  

   Hopefully in the 20 days or so it takes to get here, there’ll be english documentation.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755640#respond)

   1. **j0z0r** says:

      [August 26, 2014 at 5:54 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755773)

      It says that it is ten dollars for one… Am I missing something? I would tolly order immediately if I could get the price you guys are talking about

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755773#respond)

      1. **fdfew** says:

         [August 26, 2014 at 6:21 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755871)

         sometimes Chinese suppliers can be fast to adjust prices when demand rises quickly… it happened to me when I the news came out about the TV tuner that could be used as a universal radio receiver using software defined radio software (not sure if that is the case here though)

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755871#respond)

         1. **robin** says:

            [August 27, 2014 at 11:50 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758886)

            not this time. cause i know they make this product to take the market. But i can’t grantee they won’t raise the money by $1-$2

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758886#respond)
3. **jawsper** says:

   [August 26, 2014 at 5:38 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755730)

   Ordered myself a pair as well, Google Translate seems to work quite well on the AT commands datasheet :)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755730#respond)
4. **Nate B** says:

   [August 26, 2014 at 5:44 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755750)

   Aaaaand aliexpress takes…. no payment method I’m comfortable with. There isn’t enough profanity for how much I’m NOT giving them my credit card.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755750#respond)

   1. **RicoElectrico** says:

      [August 26, 2014 at 5:50 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755761)

      So, get a prepaid one?

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755761#respond)
   2. **John** says:

      [August 26, 2014 at 5:52 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755767)

      Why? Ali Express is a huge supplier and well respected. Further, you are not liable for fraudulent charges to your credit card. The worst case scenario is you end up making one phone call to your bank and get a new card in the mail a few days laters.

      On the other hand, Experian outright sold your data to scammers over a year ago and neglected to mention it to anyone.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755767#respond)

      1. **[Jock Murphy](https://plus.google.com/101824578182143172468)** says:

         [August 26, 2014 at 7:23 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756088)

         Hear hear! I use AliExpress and have no hesitation to use my credit card with them. They aren’t some Nocturnal Aviation (fly by night) outfit.

         I would also like to know what form of payment Nate B is comfortable.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756088#respond)

         1. **Roger Wolff** says:

            [August 27, 2014 at 12:09 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756929)

            I had a problem with a supplier once. Aliexpress then takes very long to “study the case”. By the time I had enough, I contacted the creditcard company. My “time for complaints” had expired by a month. But then they said: Hmm. we may be able to exert some pressure still, send in the form. The next day Aliexpress informed me of their decision….

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756929#respond)
      2. **[hpux735](http://www.alternet.us.com)** says:

         [August 27, 2014 at 9:22 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758500)

         My CC number WAS stolen after an AliExpress order. I don’t trust them.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758500#respond)
   3. **noname2** says:

      [August 26, 2014 at 6:13 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755837)

      With Bank of America, you can generate a credit card number on-demand and set a spending limit and the expiration date.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755837#respond)
   4. **Kris** says:

      [August 26, 2014 at 6:21 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755868)

      I recommend skipping AliExpress and going straight to Alibaba. (Although searching for this module doesn’t bring up any hits yet. I’m sure that will change in a few days.)  

      Alibaba is a whole different animal than AliExpress. You have to contact the sellers yourself and get them to give you a price quote. (Just disregard the prices listed on the site. Look for sellers with 90%+ response rate.) It can take a few days to get quotes, but you will end up with a *much* better deal. Plus you can find stuff on there that you won’t find on the “retail” sites like AliExpress and dx.com. I didn’t even go through the website itself, I paid with Paypal directly (although probably against their ToS), and it worked out great. (YMMV, though. Make sure to pay with something that has buyer protection.)  

      My only regret was not waiting a few more days before I committed… I got several price quotes that were much cheaper!

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755868#respond)

      1. **Kris** says:

         [August 26, 2014 at 6:28 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755895)

         I guess I should mention that you will probably get a much better deal (and more seller interest) if you are buying more than just a couple modules.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755895#respond)
      2. **S** says:

         [August 26, 2014 at 7:03 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756006)

         …*Make sure to pay with something that has buyer protection*…

         Like what?

         Paypal won’t give you any protection for what you paid there.  

         A credit card will only cover fraudulent charges and not without all the hassle, and a prepaid credit card, won’t be of much help either.  

         Escrow, if agreed, will raise the cost significantly for something like this.

         Lets hope that Seeedstudio get them in stock soon.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756006#respond)

         1. **Kris** says:

            [August 26, 2014 at 7:53 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756223)

            “Paypal won’t give you any protection for what you paid there.”

            Why do you say that? Although I haven’t had to test it, I can’t see anything in the Paypal user agreement that would invalidate a dispute. Direct transfer is covered:  

            ([https://www.paypal.com/webapps/mpp/ua/useragreement-full?country.x=US&locale.x=en_US#13](https://www.paypal.com/webapps/mpp/ua/useragreement-full?country.x=US&locale.x=en_US#13))

            I’ve been a Paypal member since before eBay bought it, and in every questionable situation I’ve found myself in, all I’ve had to do is threaten opening a dispute and the seller has either given me a refund or shipped me out a replacement.

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756223#respond)

            1. **healthy** says:

               [August 26, 2014 at 8:09 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756293)

               people (usually those who got jammed up paypal over accepting money for a cause against their ToS, or those who read said angry blog posts) like to hate on paypal.

               as a buyer, (and occasionally someone who uses it for casual ‘same as cash’ transfers between friends who arent luddites/angry blog post readers) its great.

               Report comment
            2. **S** says:

               [August 26, 2014 at 10:09 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756620)

               Opening a dispute with Paypal doesn’t mean that you are protected in any way, just that you are allowed to complain to the seller and this must answer to that complain through Paypal.

               When you buy through ebay, Paypal favors the buyer since the “13.2 Eligibility Requirements.” holds. With a random John Doe won’t.

               Lets say that I buy and pay for 5 from Joe Scammer and the seller sent me 1 (or 0 and provide some unnamed “tracking” number, real or not), a dispute open with Paypal favors a seller that claims that sent 5. End of the story, sadly. nothing that I could.

               Don’t assume that all your purchases are protected just paying with Paypal because are not. And most probably won’t in this specific case.

               Report comment
            3. **healthy** says:

               [August 26, 2014 at 11:29 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756844)

               S: while what you are saying is accurate with regard to paypal buyer protection (which is why a purchase is differenciated from sending money via ‘friends and family’), aliexpress basically acts like an escrow (in the event youve never used their services). the seller you buy from doesnt get your money until youve confirmed receipt, or if you do not file a dispute before a predefined grace period expires.

               Report comment
            4. **Kris** says:

               [August 27, 2014 at 1:24 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759107)

               As long as you aren’t stupid enough to use the ‘friends and family’ option when buying something, you are covered. Using the ‘pay for goods or services’ option is covered by buyer protection. It says so in the user agreement and on the first page when you click the button:  

               “No fee for you. The seller pays the fee. Plus, you’re covered by PayPal Purchase Protection.”

               Report comment
         2. **Smeeg** says:

            [August 27, 2014 at 5:53 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757840)

            Look guys, it’s FIVE DOLLARS. If it vanishes, that’s really not a lot of money.

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757840#respond)
   5. **joesugar** says:

      [August 26, 2014 at 7:02 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756005)

      I’m willing to bet they’ll be on ebay before long.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756005#respond)
   6. **[ganzuul](http://nya.dy.fi/)** says:

      [August 27, 2014 at 4:31 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759541)

      If you keep your CC maxed and only make minimal payments there’s never much to steal. Just top it off a couple of days before making a purchase.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759541#respond)
5. **bobfeg** says:

   [August 26, 2014 at 6:00 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755789)

   This is so sweet :-)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755789#respond)
6. **Kris** says:

   [August 26, 2014 at 6:09 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755827)

   Seeed has a link to the chip manufacturer’s website which has plenty of info in English.

   Seeed also has a pdf of the specs which Google Translate seems to work just fine on.  

   (Although I would find someone to double-check the translation before actually designing anything with it!)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755827#respond)
7. **[Ben Pye](http://curlybracket.co.uk/blog/)** says:

   [August 26, 2014 at 6:21 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755872)

   This is just the thing I needed to finish a project I have been working on. Got two at 10$ on their way.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755872#respond)
8. **[Bob Baddeley](http://bobbaddeley.com)** says:

   [August 26, 2014 at 6:28 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755898)

   As is usually the case with Chinese wireless modules, I’m betting they don’t have FCC, CE, or any other certifications, which means that while it is ok to use them in your hobby projects, it’s illegal to sell them inside of an end product. I wouldn’t recommend using them in any product designs in the future. $5 for a little WiFi project though… I have a couple ideas for which this would be great.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755898#respond)

   1. **[Ben Pye](http://curlybracket.co.uk/blog/)** says:

      [August 26, 2014 at 6:34 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755922)

      An end product would need certifying as a whole if you want to start going down that path…

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755922#respond)

      1. **cantido** says:

         [August 26, 2014 at 8:47 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756388)

         >An end product would need certifying as a whole  

         >if you want to start going down that path…

         boo boo wrong answer. The whole point of using FCC qualified modules is that as long as it’s the only transmitter in the product you can use the FCC qualification from the module.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756388#respond)

         1. **J.Eriksson** says:

            [August 27, 2014 at 1:31 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757127)

            Not the case with CE. It must be certified as a whole.

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757127#respond)

            1. **Jan** says:

               [August 27, 2014 at 2:51 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757351)

               It isn’t the case with FCC neither, AFAIK. Simply the fact that you connect a module to a power supply could cause it to fail EMC compliance testing due to noise being conducted over the wires.

               You always have to recertify the whole product, the pre-certified modules help only with design (you can be somewhat sure that it likely won’t do anything crazy).

               This is a common mistake people make about EMC compliance testing, unfortunately.

               Report comment
            2. **[Bob Baddeley](http://bobbaddeley.com)** says:

               [August 27, 2014 at 6:03 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757867)

               I don’t think that’s correct. Otherwise what’s the point of modular certification? I think you’re thinking of unintentional emissions testing, which is a different process and one that is much easier and cheaper. From my understanding (and I have wireless products in retail), you can use a wireless module that has modular approval, and you put the FCC ID of that module on your product, both on the packaging and on the enclosure. You do not need to get new FCC testing done UNLESS you violate the terms of the modular approval. Examples of violation would be adding a second radio that may interfere, using a different antenna with a higher gain than tested on the module, or modifying the module to get higher power.

               The second part is unintentional emissions testing, which is done on the product as a whole to make sure that it is not emitting any radiation it shouldn’t be. This is a self-certifying process, and the documents are stored at the company and not necessarily filed with the FCC, so in theory one could skip this testing if they were confident they were within the limits, and if someone complains to the FCC the company could have it tested really quick and submit those documents.

               Getting modular approval is not cheap or easy, and many chinese companies have no incentive to get it. But as a company that wants to use the module, it is risky to spend money to get those modules approved unless you can control the manufacturing process and ensure that they don’t swap out components or make changes that invalidate the approval.

               Report comment
            3. **F** says:

               [August 27, 2014 at 9:22 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758502)

               you still have to get your product certified

               certifying the pieces makes it easier to get the whole thing certified

               Report comment
   2. **[stefanhennig](http://stefanhennig.wordpress.com)** says:

      [August 26, 2014 at 11:24 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756831)

      FCC regulations set aside, the lack of ANY certification might actually prevent the goods from entering your country. I just had to have the customs return a pair of floodlights ([http://www.aliexpress.com/snapshot/6131219552.html](http://www.aliexpress.com/snapshot/6131219552.html)) because they lacked CE certificate. This is a new way of the German customs to prevent every Hans and Marie to buy their stuff in China. Oh, and getting the money back from the seller was no problem at all with AliExpress.  

      I just ordered a pair of these modules for less than EUR 8 and I will see if I can lay my hands on them.  

      BTW: Nobody in their right frame of mind will use these modules in a final product. The maker might decide tomorrow to stop making them and you would have to redo your design. It’s something to toy around with and nothing more.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756831#respond)

      1. **F** says:

         [August 27, 2014 at 9:23 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758505)

         “Nobody in their right frame of mind will use these modules in a final product. ”

         Gosh I just looked at the name of this web site, it’s not “product a day”, it’s “hack a day”

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758505#respond)
      2. **fonz** says:

         [August 28, 2014 at 3:15 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1762271)

         Preventing the average buyer, that has no way of knowing, from getting stuff that’ll potentially burn down house because it hasn’t been designed to meet CE requirements isn’t such a bad thing. If anything boards like these would probably just need a sticker that says “lab use only” to be ok

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1762271#respond)
   3. **robin** says:

      [August 27, 2014 at 11:53 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758892)

      this product is to open the market, speed up the development of IoT and build the reputation for their company. Perhaps we should only require this device work properly at this price.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758892#respond)
   4. **[Scargill](http://www.scargill.org)** says:

      [September 25, 2014 at 2:50 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1907150)

      Illegal is a little strong – you could get the end product certified – or indeed self-certify if you have the skill and confidence. Right now I’d just be happy if my little WIFI module would work. Yes, it turned up, no I can’t get a peep out of it other than a red light.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1907150#respond)
9. **[Dan](http://ack.me)** says:

   [August 26, 2014 at 6:31 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755912)

   Shameless plug:

   You can spend all your time trying to get this damn thing to work or you could buy a ready to go, well documented wifi dev board with a FREE cloud solution:

   Dev board: [http://ack.me/products/AAE001_Marlin#resources](http://ack.me/products/AAE001_Marlin#resources)  

   Free cloud solution: [https://gohack.me/](https://gohack.me/)  

   Documentation: [http://wiconnect.ack.me/1.2/general_overview](http://wiconnect.ack.me/1.2/general_overview)

   It’s not $5 but you get what you pay for ;)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755912#respond)

   1. **avrpunk** says:

      [August 26, 2014 at 6:39 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755937)

      Clearly you don’t get a lot for what you pay for, or everyone wouldn’t be flocking to the ESP8266.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755937#respond)
   2. **[Jock Murphy](https://plus.google.com/101824578182143172468)** says:

      [August 26, 2014 at 7:20 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756076)

      Do you? The CC3000 costs about $20 in quantity 1, which is still cheaper than the non dev board modules available on ack.me (nice pun BTW). Are you saying the CC3000 is somehow lesser than what ack.me is selling? I am going to bet not.

      And I wish people would stop saying “free” when they mean “bundled”. GoHack.me looks to be very cool, and quite useful for many uses; but not the ones I am interested in making. So instead of being free, it is really something I am being charged for but don’t need.

      You would have been more on-base by saying “It is a more complete solution”, or “here is an alternate solution”, or even “here is a more hobbyist friendly solution”; than implicitly maligning the subject of the post.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756076#respond)
   3. **NotArduino** says:

      [August 26, 2014 at 7:21 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756080)

      Hmm why spend all my time learning your API doing things on your dev board when there’s a $5 board I can plug into my existing setup?  

      (and please excuse my idiocy, but I did not see how to sign up for your cloud solution without having purchased a dev board…so I don’t understand how it’s free.)

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756080#respond)
   4. **NotArduino** says:

      [August 26, 2014 at 7:57 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756237)

      Also, I didn’t know HaD offered free advertising in the form of spam comments that add absolutely nothing to the subject matter. Your expertise certainly could have enlightened us as to you are name calling it a “damn thing”. Does it have bad range? Data integrity problems? Impress us!

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756237#respond)
   5. **healthy** says:

      [August 26, 2014 at 8:12 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756299)

      ‘gohack.me’ just sounds like you are asking for it (and itll probably happen eventually; meta.)!  

      -you- can rely on ‘the cloud’, not for me, thanks.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756299#respond)
   6. **m1ndtr1p** says:

      [August 26, 2014 at 9:08 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756429)

      Right $5 for this vs $85 for your board? I’ll take my chances with this $5 module, I can buy a dozen of them for less than the cost of your board…

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756429#respond)
   7. **robin** says:

      [August 27, 2014 at 6:18 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759815)

      i will buy this board if they make their “free cloud” open source, so that i can build my own cloud.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759815#respond)
   8. **[Scargill](http://www.scargill.org)** says:

      [September 26, 2014 at 3:55 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1915323)

      And you’d use such an expensive device to turn a light on and off? I think not.. the whole point surely of cheap WIFI would be to control and monitor – cheaply.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1915323#respond)
10. **mhespenh** says:

   [August 26, 2014 at 6:36 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755925)

   Aaaaaaaand like that, out of stock :/

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755925#respond)

   1. **[Brian Benchoff](https://plus.google.com/+BrianBenchoff)** says:

      [August 26, 2014 at 6:38 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755933)

      The Seeed link was out of stock when I wrote this.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755933#respond)

      1. **CodeRed** says:

         [August 27, 2014 at 6:29 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757948)

         No ebay search results either. $5 is parts drawer filler price.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757948#respond)
11. **Gyre** says:

   [August 26, 2014 at 6:39 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755939)

   The ‘PRC Backdoor of Things”

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755939#respond)

   1. **[Ben Pye](http://curlybracket.co.uk/blog/)** says:

      [August 26, 2014 at 6:44 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1755950)

      Would be fairly easy to check, just monitor the network access of this with Wireshark say. There’s no other way your data is going anywhere. If everything Chinese has a backdoor then I think we have bigger problems that a WiFi module in an IoT application.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1755950#respond)

      1. **[ganzuul](http://nya.dy.fi/)** says:

         [August 27, 2014 at 6:03 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759785)

         Just might want to use an SDR for that, if you go down that route. If you do you have a lot of attack vectors that deserve equal attention.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759785#respond)
      2. **_bla_** says:

         [September 9, 2014 at 11:57 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1806600)

         Wireshark does not really help you. A backdoor does not require any special transmissions under normal circumstances. It could just be there and wait for a special knock sequence to grant access. Unless you know about this sequence or you capture someone transmitting it to your device, you will never know that it exists.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1806600#respond)
   2. **kerimil** says:

      [August 26, 2014 at 9:28 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756481)

      so you’re saying I should be suspicious of everything made in murica?

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756481#respond)

      1. **Rob** says:

         [August 27, 2014 at 7:45 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758183)

         probably not a bad policy. heck, I’m suspicious of anything made anywhere. I’ve got relatives that *insist* they were made in North Carolina… and I’m very suspicious of them.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758183#respond)

         1. **kerimil** says:

            [August 27, 2014 at 12:00 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758916)

            heh good one. Naah but seriously I am asking a valid question. You ppl seem to be afraid of Chinese stuff, but face the reality – we have done it before them we are doing it now. Our economy prospers because of this – not because our stuff is better/cheaper than their stuff, but because we cheat and have been using industrial espionage for decades.

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758916#respond)
   3. **millsy** says:

      [September 11, 2014 at 1:56 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1811562)

      Why should the NSA have all the fun?

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1811562#respond)
12. **onebiozz** says:

   [August 26, 2014 at 7:32 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756129)

   not sold outside of china? will this thing spew RF all over the place?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756129#respond)

   1. **TacticalNinja** says:

      [August 27, 2014 at 1:48 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757180)

      Don’t all RF transmitters do? Unless you are referring to frequency, yes it might. Printed antennas are generally a bad idea since touching the board, or not property grounding the board may result to frequency shifting (probably not that much, but you get my point).

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757180#respond)

      1. **Dodo** says:

         [August 27, 2014 at 2:33 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757308)

         It may shift the resonance of the antenna if you touch it, but it will not shift the transmitter frequency, since the antenna is normally not used as part of the tuned circuit in the LO (only in really really cheap transmitters)

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757308#respond)

         1. **nes** says:

            [August 27, 2014 at 5:42 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759708)

            This version appears to have a chip antenna: [http://www.aliexpress.com/item/ESP8266-serial-WIFI/2020120903.html](http://www.aliexpress.com/item/ESP8266-serial-WIFI/2020120903.html)

            So, stupid question time… DNS protocol appears to be missing from the AT command set. Would you have to implement it yourself and hard code in IP addresses of known DNS servers (e.g. 8.8.8.8)?

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759708#respond)

            1. **bert** says:

               [August 27, 2014 at 11:47 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1760444)

               I can confirm that the dns.o object file for the lwIP library delivered with the “SDK” is indeed empty, so they will quite likely have disabled that part. I’m not sure what is actually on those devices, though.

               Hard-coding a DNS resolver IP address in your application is not too bad though: lwIP does it this way anyhow (by default, according to the sources, it uses resolver1.opendns.com).

               Report comment
13. **jackpipe** says:

   [August 26, 2014 at 7:49 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756205)

   They seem pretty coy about the “RISC cpu”.  

   From the SDK it looks like it’s 80MHz, 32 bit, and using the xtensa xcc (a gcc derivative?), so maybe it’s using a cadence xtensa core?  

   If the SDK can be made to work for free that’s should obviate the need for a separate microcontroller, and give apps high bandwidth direct network access rather than a pathetic serial link – a big step up.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756205#respond)

   1. **bert** says:

      [August 27, 2014 at 12:33 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759017)

      From the compiler strings in the libraries shipped with the “SDK” (which is more an example than a proper SDK) it follows that the CPU is a Tensilica Xtensa LX3. Apparently it is indeed clocked at 80MHz.

      Reverse engineering of any firmware (if required) may be hard: those CPUs have extensible instruction sets (by means of Tensilica Instruction Extensions) that allow the instruction set to be extended with non-standard complex instructions. While this allows for fast complex operations under limited clock speed or power consumption, it makes disassembly of program code non-straightforward.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759017#respond)
14. **marcus** says:

   [August 26, 2014 at 8:02 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756263)

   esp8266 is TOO new (as of Aug 27)..  

   if u are interested to STUDY it (instead of USE it), that’s fine to get some now(27 Aug)

   very cheap..ok..let me use the words ‘low cost’..  

   RMB 20 for a module, (NOT just the chip. It needs an external serial Flash to store the Application Firmware)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756263#respond)
15. **Gr0b** says:

   [August 26, 2014 at 8:18 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756307)

   it might also be worth mentioning that you can also get a few other similar modules for about the same price (like the MT7681 for ~$6)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756307#respond)

   1. **jacksonliam** says:

      [August 27, 2014 at 2:07 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757242)

      That looks good, have you used one or had any luck with it? Do you know if it sleeps well?

      Its $6 if you buy 5, or about $11 individually from aliexpress sellers that don’t appear too dodgy, so looks pretty comparable in price.

      I might order 5 and stick the other 4 on eBay.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757242#respond)

      1. **[gr0b](http://gr0b.blogspot.com.au/)** says:

         [August 27, 2014 at 4:49 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757668)

         I have not tried them yet, I want to get all the documentation and SDK before I place an order.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757668#respond)
   2. **[Scargill](http://www.scargill.org)** says:

      [September 26, 2014 at 3:58 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1915344)

      Nothing on Ebay for that item yet. Many of us outside of the US need to order from China as US postage tends to be unfeasably high.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1915344#respond)
16. **bobfeg** says:

   [August 26, 2014 at 10:46 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756723)

   What would REALLY be nice is a complete WiFi solution in a DIP package..antenna and all… with FCC cert. An extra, low-end uC in the DIP like a cheap ARM that a developer could use would really make it sweet. The uC handling the WiFi chores would just be too busy for much of a user program. A 28 pin DIP would be about right.

   You could do an awful lot with such a two uC single DIP solution.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756723#respond)

   1. **jacksonliam** says:

      [August 27, 2014 at 2:13 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757251)

      Why? Smt is cheaper and easier. If you want to breadboard just use a breakout!

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757251#respond)
   2. **dana** says:

      [August 27, 2014 at 5:40 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757808)

      If I’m reading the datasheet correctly, XBee Wi-Fi modules from Digi are FCC certified.

      Technically they are in a DIP package and they have 10 digital I/Os and 4 ADC inputs. Easy enough to interface them to a Teensy 3.1 or equivalent, they’re not $5 a piece though.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757808#respond)
17. **HackJack** says:

   [August 26, 2014 at 11:02 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756772)

   What kind of micro-controller are you guys using? I mean, USB WiFi dongle can be found for less than $5, right?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756772#respond)

   1. **healthy** says:

      [August 26, 2014 at 11:31 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756851)

      lol USB

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756851#respond)
   2. **AKA the A** says:

      [August 26, 2014 at 11:36 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756867)

      But you will have to run USB master AND the TC-IP stack on the “micro”, not exactly trivial.  

      The whole point of this thing is that you feed a FIFO with a simple bus (at a speed a >$1 micro can handle) and the module does the time-critical stuff which would force you to use a much beefier (not necessarily more expensive though :D) micro…

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756867#respond)

      1. **jackpipe** says:

         [August 27, 2014 at 5:11 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757722)

         An event more important point is that you can use the onboard cpu for application code, so you don’t even need a separate micro for simple apps.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757722#respond)
18. **Darryl Smith VK2TDS** says:

   [August 26, 2014 at 11:26 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756837)

   In terms of the pdf files, I can work out the software interface without needing to get a ingle word translated. The slight unknown for me at the moment is if the device acts like bluetooth devices and modems with respect to connections when data comes in, and my guess is that it does.

   I am still not clear in my mind if this works on 5 ghz too. If it does, then bonus.

   And the one thing that is probably missing is the over the air configuration. Without that, things are much harder. Not sure if you can set this up in infrastructure mode, and then build a http sever for configuration, or if the is another way to configure over the air.

   Darryl

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756837#respond)

   1. **[Ben Pye](http://curlybracket.co.uk/blog/)** says:

      [August 27, 2014 at 12:00 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758913)

      The datasheet for the IC indicates 5GHz operation.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758913#respond)

      1. **[Ben Pye](http://curlybracket.co.uk/blog/)** says:

         [August 27, 2014 at 12:00 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758917)

         And WiFi direct to address the OTA configuration.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758917#respond)
19. **[Thomas Jespersen](http://blog.tkjelectronics.dk)** says:

   [August 27, 2014 at 12:11 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1756931)

   Seems like at least the most usefull parts of the documentation has been translated here: [http://www.electrodragon.com/w/Wi07c](http://www.electrodragon.com/w/Wi07c)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1756931#respond)
20. **arachnidster** says:

   [August 27, 2014 at 2:13 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757252)

   Mirobot, a recent kickstarter project, uses a similar cheap wifi module – this one here: [http://en.usr.cn/Tiny-size-low-power-uart-ttl-to-802.11b-g-n-low-price-wifi-module](http://en.usr.cn/Tiny-size-low-power-uart-ttl-to-802.11b-g-n-low-price-wifi-module)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757252#respond)
21. **[zarya](https://nurdspace.nl/)** says:

   [August 27, 2014 at 2:37 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757318)

   I did some translation from the chinees datasheet in to english

   most of the translation is done, some tables still needs to be translated

   [https://nurdspace.nl/ESP8266](https://nurdspace.nl/ESP8266)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757318#respond)
22. **[michielbrink](http://tkkrlab.nl)** says:

   [August 27, 2014 at 3:30 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757458)

   [http://nurdspace.nl/ESP8266](http://nurdspace.nl/ESP8266) English documentation ;-)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757458#respond)
23. **[Nagy István](https://www.facebook.com/nagy.istvan.902)** says:

   [August 27, 2014 at 3:53 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757535)

   From the specification it seems to me that this module is 3.3V only both power and data PIN wise so for Arduino it needs a level shifter. Can somebody confirm this for me?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757535#respond)

   1. **Andrew** says:

      [August 27, 2014 at 4:57 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757683)

      I can’t confirm that, but I can point out that there are 3.3V versions of Arduino, so the problem would just go away.

      I am using one now, because I am driving an SD Card, which requires a 3.3V interface, and I didn’t want to use a level shifter.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757683#respond)
   2. **E-Penguin** says:

      [August 27, 2014 at 5:11 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757723)

      Not necessarily; you could use a pair of resistors to make a voltage divider on the TX and the RX will be OK with 3.3v. I’ve used this setup in the past.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757723#respond)
24. **mickeey** says:

   [August 27, 2014 at 5:18 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757742)

   [http://ogemray-wireless.en.alibaba.com/product/1999526540-222543357/GWF_KM22_APP_available_MT7681_home_automation_low_cost_wifi_module.html?edm_src=sys&edm_type=fdbk&edm_grp=0&edm_cta=read_msg&edm_time=realtime&edm_ver=e](http://ogemray-wireless.en.alibaba.com/product/1999526540-222543357/GWF_KM22_APP_available_MT7681_home_automation_low_cost_wifi_module.html?edm_src=sys&edm_type=fdbk&edm_grp=0&edm_cta=read_msg&edm_time=realtime&edm_ver=e)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757742#respond)
25. **qbert** says:

   [August 27, 2014 at 5:42 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757813)

   3.34

   [http://www.88im.com/Item/40484626466](http://www.88im.com/Item/40484626466)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757813#respond)

   1. **englund** says:

      [August 27, 2014 at 6:26 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757934)

      Has anyone ordered from LANSeek? (88im.com)

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757934#respond)
   2. **greenbacks** says:

      [August 27, 2014 at 6:49 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758012)

      + shipping = ~$4.56

      plus I’ve never heard of these guys so not sure if reliable.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758012#respond)

      1. **F** says:

         [August 27, 2014 at 9:27 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758517)

         it would be a terrible shame to lose so much money

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758517#respond)
26. **Ignas** says:

   [August 27, 2014 at 6:11 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1757886)

   We should make a group buy!  

   Found them for 3$, add 1$ for shipping, so who’s in?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1757886#respond)
27. **[rasz_pl](http://raszpl.blogspot.com/)** says:

   [August 27, 2014 at 7:16 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758073)

   its not a datasheet, its a PR blurb with confidential watermarking. Chinese people are soooooo funny, they think this confidential watermark makes this look more professional.

   My guess is ARM core inside is not properly licensed from ARM?  

   Most important part of the puzzle – SDK – is missing, making it a black box

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758073#respond)

   1. **Dodo** says:

      [August 27, 2014 at 7:28 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758117)

      From the provided makefile it seems the core is the Tensilica Xtensa which is a MIPS derivative instead of ARM. xt-xcc is not freely available, but there is a gcc that can target this CPU architecture. The xcc is this gcc with additional options to allow saving the intermediate representation and a closed source program that does additional optimizations on this IR.

      Unfortunately only binary blob drivers are provided for the hardware in the SoC, which makes writing your own software more difficult, but as far as I can see everything is available (but documented in Chinese).

      Simply using it with another MCU seems trivial.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758117#respond)

      1. **[rasz_pl](http://raszpl.blogspot.com/)** says:

         [August 27, 2014 at 8:38 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758362)

         Doh, somehow I missed SDK link :/ mea culpa  

         I guessed arm because pr blurb mentioned AMBA

         Xtensa – same core that runs inside Radeons  

         [http://hackaday.com/2012/10/08/stm32-driving-a-pcie-video-card/](http://hackaday.com/2012/10/08/stm32-driving-a-pcie-video-card/)

         they sure get points for eccentricity, but its still a black box

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758362#respond)
      2. **Dodo** says:

         [August 27, 2014 at 8:46 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758400)

         AMBA is an open standard (afaik royalty free). You can buy a lot of IP with this interface. It is a trademark owned by ARM, but is used in a lot more devices.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758400#respond)
28. **[unmarcos (@unmarcos)](http://twitter.com/unmarcos)** says:

   [August 27, 2014 at 8:15 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758280)

   I found more Info here…  

   [http://www.mikrocontroller.net/articles/ESP8266](http://www.mikrocontroller.net/articles/ESP8266)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758280#respond)
29. **Fredrik** says:

   [August 27, 2014 at 8:26 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758318)

   That was quick [https://nurdspace.nl/ESP8266#Translated_datasheet](https://nurdspace.nl/ESP8266#Translated_datasheet) ;)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758318#respond)

   1. **[cpldcpu](http://cpldcpu.wordpress.com)** says:

      [August 27, 2014 at 12:12 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758950)

      Sounds like the output of an automatic translator?

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758950#respond)

      1. **F** says:

         [August 27, 2014 at 1:41 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759144)

         These translators are not so good with prose and poetry but for technical manuals I find that they work pretty well. But I do wonder why so many of these technical translations from Chinese contain the word “baby” in so many different contexts.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759144#respond)
30. **F** says:

   [August 27, 2014 at 9:18 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758488)

   Is this “Internet of things” actually going to go anywhere without IPv6 support?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758488#respond)

   1. **David** says:

      [August 27, 2014 at 9:41 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758554)

      Sure, WiFi is inherently short range, so the IPv4 devices will have connect to local routers anyway, using local IP addresses.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758554#respond)

      1. **robin** says:

         [August 27, 2014 at 11:58 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758906)

         take one step at a time, i’ve seen the light of wifi in IoT. as the cost problem is solved, high power consumption is next thing to solve, and ipv6 is not far.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758906#respond)
      2. **F** says:

         [August 27, 2014 at 1:29 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759119)

         He he he let’s look at the track record of embedded devices and firmware upgrades, I gotta laugh if you think you are gonna get IPv6 upgrades for your devices. “One step at a time” is really “take one step and you’re stuck”

         It’s unclear how useful it is to have a sensor network behind a NAT, by the time you get done configuring your NAT and punching the right holes in it, you’ve got an unsecure unstable mess.

         IPv4 is completely inadequate for even configuring a large network. You need a DHCP server, There is no mechanism for autonomous address discovery.

         Look at all the problems in the data center with provisioning networks. Even with a hundred systems or so you get terrible issues with leases and congestion. Okay now imagine this issue in everybody’s house when they have thousands of sensors embedded in the furniture and the appliances and the building itself.

         Like I said, the “Internet of things” is dead in the water without IPv6.

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759119#respond)

         1. **robin** says:

            [August 27, 2014 at 6:03 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759787)

            the industry evolves slowly, we need sth to open the market and can’t require it to be perfect. when enough people use wifi in iot, we will have device compatible with ipv4/ipv6. And when enough people have that, we can drop ipv4. I don’t expect i’ll get any upgrade in any device, i just saying that we should have patience.

            Report comment

            [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759787#respond)
31. **yasu** says:

   [August 27, 2014 at 9:20 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758496)

   The translation… better to be careful on electronics literature. “不用的时候应该悬空” == “This pin is active low when not should be left unconnected”? Guess what that means?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758496#respond)

   1. **robin** says:

      [August 27, 2014 at 11:48 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758881)

      it means: make it unconnected when it’s not used.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758881#respond)
   2. **JohnHJ** says:

      [August 27, 2014 at 11:53 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758893)

      When the pin is not connected it should be left floating.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758893#respond)
   3. **F** says:

      [August 27, 2014 at 1:33 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759129)

      add a comma and the sentence is completely unambiguous

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759129#respond)
   4. **yasu** says:

      [August 28, 2014 at 7:30 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1761371)

      Wow, my grammar really sucks! I can’t quite understand the English translation..

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1761371#respond)
32. **robin** says:

   [August 27, 2014 at 12:03 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758924)

   in china, this product is a ice breaker for IoT industry. RMB15=$2.3 without deliver fee. this product come at the perfect time when we are about to build smart stuff.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758924#respond)
33. **bafeigum** says:

   [August 27, 2014 at 12:04 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1758931)

   If anyone is interested, I have created a Hackaday Project page where I will research these modules and write a driver.

   [http://hackaday.io/project/2879-ESP8266-WiFi-Module-Library](http://hackaday.io/project/2879-ESP8266-WiFi-Module-Library)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1758931#respond)
34. **Necromant** says:

   [August 27, 2014 at 1:30 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759121)

   Okay, thanks for the tip, just ordered a few. Looks like we have an SPI flash + a dumb MCU with a bunch-o-SRAM, no openwrt can be put into it unlike HLK-RM04….  

   Looking at the SDK… We have lwip there as a binary blob, as well as some more binary blobs for wifi stuff. Paranoids won’t be happy/Stallman won’t approve.  

   Compiles with gcc, weird architecture prefix: ‘xt-‘ Looks like getting hold of the proper gcc will be a separate quest. inside stuff dates back to 2010.  

   Code is not total crap, but has a bad smell. I personally don’t like they closed-sources their lwip build. Why would they do so if lwip is opensource?  

   Anyways, will have to wait till hw arrives.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759121#respond)

   1. **[Sprite_tm](http://spritesmods.com)** says:

      [August 27, 2014 at 2:21 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759256)

      It’s an Xtensa architecture, which is supported by gcc. The firmware seems to use some BSD stuff: I see the BSD WLAN stack inthere, hostapd/wpa_supplicant, lwip as you already mentioned and some more. The driver for at least one other SDIO WiFi card these guys produce is findable with some effort (ESP8089 iirc). All in all, it may be feasible to develop an open-source replacement for this.

      Anyway, I ordered 5. Worst case, I can control them using AT commands. Better case: I can use the SDK to put the code in the device itself. Best case: we get an open-source SDK somehow.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759256#respond)
   2. **bert** says:

      [August 27, 2014 at 2:49 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1759304)

      GCC with Xtensa support will do, AFAICS those CPUs are hugely backwards-compatible. You can find xtensa cross-compiler packages for Fedora, or download binaries that run on any x86/x86_64 Linux installation from kernel.org[1]. Getting your code working together with the binary blob, and actually running it on the device itself may well be a harder problem than compiling the code in the first place.

      Re lwIP: they have “forgotten” to include the necessary copyright notice in their “SDK” distribution. Apart from that, they are allowed to distribute a closed-source modified lwIP binary since lwIP is licensed under the BSD licence[2].  

      Still, I agree with you that I would prefer to be able to read and modify the source they have used.

      [1] [https://www.kernel.org/pub/tools/crosstool/files/bin/x86_64/4.6.3/x86_64-gcc-4.6.3-nolibc_xtensa-linux.tar.xz](https://www.kernel.org/pub/tools/crosstool/files/bin/x86_64/4.6.3/x86_64-gcc-4.6.3-nolibc_xtensa-linux.tar.xz) (obviously the x86_64 version)  

      [2] [http://lwip.wikia.com/wiki/License](http://lwip.wikia.com/wiki/License)

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1759304#respond)
35. **der_nachbauer** says:

   [August 28, 2014 at 3:17 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1760842)

   Also ordered 5.  

   Inside the EU, use Electrodragon:  

   [http://www.electrodragon.com/product/esp8266-wi07c-wifi-module/](http://www.electrodragon.com/product/esp8266-wi07c-wifi-module/)  

   Ships faster than directly buying from china [ED has a stock in belgium], no taxes, and finally the modules are currently sold cheaper by ED than e.g. aliexpress [€3.41 vs €3.81, the latter currently being cheapest offer on AE (free shipping only)].

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1760842#respond)

   1. **jacksonliam** says:

      [August 28, 2014 at 5:17 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1761107)

      Nice, thanks for the tip!

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1761107#respond)
36. **spacejunkie** says:

   [August 28, 2014 at 6:30 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1761232)

   Does this module support listing MAC addresses of nearby WiFi access points? From the AT command list, it seems it only supports listing of SSIDs not MAC Adresses. Has anyone been successful in getting list of nearby WiFi Access Pointss?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1761232#respond)
37. **[ru4mj12 (@ru4mj12)](http://twitter.com/ru4mj12)** says:

   [August 28, 2014 at 8:54 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1761556)

   So just to start with a known working setup, did they compile under Windows or Linux x86/x64?

   Is there a trial or free version of the Tensilica Xtensa LX3 compiler that’ll work with the ESP8266 / ESP8089?

   Also, so does it link to the lwip lib, or are they using their own tcp/ip stack?

   BTW, what is an “AT Command”?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1761556#respond)

   1. **Kris** says:

      [August 28, 2014 at 9:49 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1761646)

      I sense a millenial in our midst.  

      [http://www.dialupsound.com/](http://www.dialupsound.com/)

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1761646#respond)
38. **Charles Anon** says:

   [August 28, 2014 at 2:34 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1762180)

   I was going to buy a few of these but it doesn’t look like aliexpress supports HTTPS at all! I’ll have to wait until they show up on eBay I guess.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1762180#respond)
39. **Steve C** says:

   [August 28, 2014 at 3:07 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1762250)

   Does this also have Bluetooth? if not, what is the I2S used for, or is this simply a feature of the embedded processor for use with custom firmware?

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1762250#respond)
40. **[stuff4pi](http://stuff4pi.wordpress.com)** says:

   [August 29, 2014 at 7:50 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1764750)

   18 rmb (3 USD) on Taobao (only for Chinese)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1764750#respond)
41. **Steve C** says:

   [August 29, 2014 at 11:39 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1765304)

   $4.50 at electrodragon. Just ordered some. Lots of other interesting stuff at pretty good prices too.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1765304#respond)

   1. **der_nachbauer** says:

      [August 29, 2014 at 2:19 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1765677)

      @Steve C:  

      Highly recommend this multimeter:  

      [http://www.electrodragon.com/product/full-function-multimeter/](http://www.electrodragon.com/product/full-function-multimeter/)  

      Got one in a former order, just wanted to have an extra MM [You can’t ever have enough of ’em] and was amazed.  

      Functions are good, but the display is the thing.  

      It’s almost ridiculous how big it is – good to read even at greater distances.  

      Didn’t ever regret the purchase.

      [to myself: _really_ have to contact ED for ad reward …]

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1765677#respond)

      1. **Steve C** says:

         [August 29, 2014 at 3:09 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1765772)

         Ooohhhhhh noooooooo they have a yellow border !!!!! They won’t make it through US customs !!!!! ;-)

         Report comment

         [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1765772#respond)
42. **[Zaid Pirwani](http://ZaidPirwani.com)** says:

   [August 31, 2014 at 8:08 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1771213)

   so anyone here got their hands on this new thingy…?

   * just putting this here to get notifications if someone does report back here

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1771213#respond)
43. **der_nachbauer** says:

   [September 1, 2014 at 1:34 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1775533)

   Still waiting for delivery.  

   [Also just subscribing for follow-ups.]

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1775533#respond)
44. **[trotzgatan](http://gizmosnack.blogspot.se/)** says:

   [September 4, 2014 at 8:10 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1786144)

   This is a great tutorial if it works:  

   [https://www.zybuluo.com/kfihihc/note/31135](https://www.zybuluo.com/kfihihc/note/31135)  

   (still waiting for mine to come)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1786144#respond)
45. **[jpitz31](http://joepitz.wordpress.com)** says:

   [September 6, 2014 at 6:25 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1796422)

   Just ordered 5 from Electrodragon, My wife is Chinese, we will sit down and between the both of us will take a stab at translating the documents. I I get the translation done I will post on the HAD Projects site

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1796422#respond)
46. **[Lan Xuying](https://www.facebook.com/lan.xuying)** says:

   [September 9, 2014 at 4:53 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1805349)

   the developers have already quadrupled their US$4 500 funding goal with 50 days left in the campaign. At this rate, there’s no telling how much the project will raise by the end of its two month stint.  

   [http://igg.me/at/xwifi/x/8402360](http://igg.me/at/xwifi/x/8402360)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1805349#respond)
47. **[JanisAlnis](http://85.254.232.222/webcammob3/)** says:

   [September 13, 2014 at 6:28 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1819543)

   Texas Instruments released Energia for CC3200. It includes Iot example upload to Xively. Quick first try blog here:  

   [http://www.element14.com/community/people/janisalnis/blog/2014/09/13/energia-is-out-there-for-cc3200](http://www.element14.com/community/people/janisalnis/blog/2014/09/13/energia-is-out-there-for-cc3200)

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1819543#respond)
48. **[charliex](http://032.la)** says:

   [September 15, 2014 at 10:44 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1827178)

   i bought from this guy, [http://www.aliexpress.com/item/25pcs-lot-ESP8266-WIFI-serial-module-free-shipping/2032137448.html](http://www.aliexpress.com/item/25pcs-lot-ESP8266-WIFI-serial-module-free-shipping/2032137448.html) dhl says delivery today

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1827178#respond)

   1. **Taz Cast** says:

      [September 19, 2014 at 8:48 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1843342)

      How did it go? Do you still need an external antenna for it to work?

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1843342#respond)
49. **[Scargill](http://www.scargill.org)** says:

   [September 25, 2014 at 3:48 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1907612)

   Electrodragon wanted postage to the UK, took it up to $8+ – think I’ll wait for China delivery – my first one arrived this morning – it’s dead – blue light part on – output sitting at 1.1v… not good.

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1907612#respond)

   1. **[Scargill](http://www.scargill.org)** says:

      [September 26, 2014 at 4:05 am](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1915429)

      Update: Got it “working” – it will say hello etc to me an occasionally hook into the WIFI – but it’s returning different info to the examples – most examples show on reset it sending “ready” – mine says “ok” – that’s a worry.

      Report comment

      [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1915429#respond)
50. **[Pavel Sulimenko](https://www.facebook.com/pavel.sulimenko)** says:

   [October 8, 2014 at 2:46 pm](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#comment-1971024)

   Guys, got mine yesterday and spent long 5 hours until figured my modules run at 115200 baud and have RST on pin that should be CH_PD

   so be aware  

   my modules came from aliexpress seller Tumbler hong

   Report comment

   [Reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/?replytocom=1971024#respond)

## Leave a Reply [Cancel reply](https://hackaday.com/2014/08/26/new-chip-alert-the-esp8266-wifi-module-its-5/#respond)

Please be kind and respectful to help make the comments section excellent. ([Comment Policy](https://hackaday.com/policies/))

This site uses Akismet to reduce spam. [Learn how your comment data is processed.](https://akismet.com/privacy/)

## Search

## Never miss a hack

[Follow on facebook](https://www.facebook.com/pages/Hack-a-Day/136115233068429)
[Follow on twitter](https://twitter.com/hackaday)
[Follow on youtube](https://www.youtube.com/user/hackaday)
[Follow on rss](https://hackaday.com/blog/feed/)
[Contact us](mailto:tips@hackaday.com)

## Subscribe

## If you missed it

- [![](https://hackaday.com/wp-content/uploads/2026/12/Renaissance_thumbnail.png?w=600&h=600)](https://hackaday.com/2026/12/03/some-renaissance-men-were-women/)

   ## [Some Renaissance Men Were… Women](https://hackaday.com/2026/12/03/some-renaissance-men-were-women/)

   [52 Comments](https://hackaday.com/2026/12/03/some-renaissance-men-were-women//#comments)
- [![](https://hackaday.com/wp-content/uploads/2026/12/SonicCargo_thumbnail.png?w=600&h=600)](https://hackaday.com/2026/12/02/the-underwhelming-supersonic-cargo-service-died-in-the-20th-century/)

   ## [The Underwhelming Supersonic Cargo Service That Died In The 20th Century](https://hackaday.com/2026/12/02/the-underwhelming-supersonic-cargo-service-died-in-the-20th-century/)

   [22 Comments](https://hackaday.com/2026/12/02/the-underwhelming-supersonic-cargo-service-died-in-the-20th-century//#comments)
- [![](https://hackaday.com/wp-content/uploads/2026/11/CultivatedMeat_thumbnail.png?w=600&h=600)](https://hackaday.com/2026/12/01/what-happened-to-the-cultivated-meat-revolution/)

   ## [What Happened To The Cultivated Meat Revolution?](https://hackaday.com/2026/12/01/what-happened-to-the-cultivated-meat-revolution/)

   [66 Comments](https://hackaday.com/2026/12/01/what-happened-to-the-cultivated-meat-revolution//#comments)
- [![](https://hackaday.com/wp-content/uploads/2026/11/mvx450_thumb.jpg?w=600&h=600)](https://hackaday.com/2026/11/30/teardown-audiovox-mvx-450/)

   ## [Teardown: Audiovox MVX-450](https://hackaday.com/2026/11/30/teardown-audiovox-mvx-450/)

   [9 Comments](https://hackaday.com/2026/11/30/teardown-audiovox-mvx-450//#comments)
- [![](https://hackaday.com/wp-content/uploads/2026/11/Simon_thumbnail.png?w=600&h=600)](https://hackaday.com/2026/11/25/first-smartphone-think-blue/)

   ## [First Smartphone? Think Blue](https://hackaday.com/2026/11/25/first-smartphone-think-blue/)

   [36 Comments](https://hackaday.com/2026/11/25/first-smartphone-think-blue//#comments)

[More from this category](https://hackaday.com/category/featured/)

## Our Columns

- [![](https://hackaday.com/wp-content/uploads/2015/09/links-thumb.jpg?w=600&h=600)](https://hackaday.com/2026/12/06/hackaday-links-december-6-2026/)

   ## [Hackaday Links: December 6, 2026](https://hackaday.com/2026/12/06/hackaday-links-december-6-2026/)

   [3 Comments](https://hackaday.com/2026/12/06/hackaday-links-december-6-2026//#comments)
- [![](https://hackaday.com/wp-content/uploads/2024/04/PCBdesign_thumbnail.png?w=600&h=600)](https://hackaday.com/2026/12/05/dont-forget-the-test-points/)

   ## [Don’t Forget The Test Points](https://hackaday.com/2026/12/05/dont-forget-the-test-points/)

   [20 Comments](https://hackaday.com/2026/12/05/dont-forget-the-test-points//#comments)
- [![](https://hackaday.com/wp-content/uploads/2016/05/microphone-thumb.jpg?w=600&h=600)](https://hackaday.com/2026/12/04/hackaday-podcast-episode-397-polymaths-packets-and-pocketwatches/)

   ## [Hackaday Podcast Episode 397: Polymaths, Packets, And Pocketwatches](https://hackaday.com/2026/12/04/hackaday-podcast-episode-397-polymaths-packets-and-pocketwatches/)

   [4 Comments](https://hackaday.com/2026/12/04/hackaday-podcast-episode-397-polymaths-packets-and-pocketwatches//#comments)
- [![](https://hackaday.com/wp-content/uploads/2016/01/darkarts-thumb.jpg?w=600&h=600)](https://hackaday.com/2026/12/04/this-week-in-security-air-force-cloud-breach-1password-hacked-usb2shell-crypto-bombshells/)

   ## [This Week In Security: Air Force Cloud Breach, 1Password Hacked, Usb2shell, Crypto Bombshells](https://hackaday.com/2026/12/04/this-week-in-security-air-force-cloud-breach-1password-hacked-usb2shell-crypto-bombshells/)

   [13 Comments](https://hackaday.com/2026/12/04/this-week-in-security-air-force-cloud-breach-1password-hacked-usb2shell-crypto-bombshells//#comments)
- [![](https://hackaday.com/wp-content/uploads/2020/05/LinuxFu-thumb.jpg?w=600&h=600)](https://hackaday.com/2026/12/03/linux-fu-the-wayland-submission/)

   ## [Linux Fu: The Wayland Submission](https://hackaday.com/2026/12/03/linux-fu-the-wayland-submission/)

   [87 Comments](https://hackaday.com/2026/12/03/linux-fu-the-wayland-submission//#comments)

[More from this category](https://hackaday.com/category/hackaday-columns/)

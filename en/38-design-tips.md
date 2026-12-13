# 33 Design for Developers in a Hurry

You don’t need to have a designer to spark joy in your work. But it is important - rationally or not, people simply pay more attention to demos with nicer designs than demos that don’t. That’s the idea of Sparking Joy - adding lightweight touches to delight users!

> “I don’t consider myself a designer. I consider myself a developer who can design… **I create designs so that people are interested in my code**.” *- [Sarah Drasner](https://frontendmasters.com/courses/design-for-developers/designer-vs-developer/)*

This may just be a nice-to-have for a backend developer, but if you do any frontend work at all, it is surely an advantage to show that you can add some design flair, without direction from a card-carrying Designer.

<a id="spark-joy-repo"></a>

## 33.1 Spark Joy Repo

**You can find a full, maintained, curated directory of everything below** at its dedicated repo: <https://github.com/sw-yx/spark-joy>. The intent of this section is primarily to give you a high level overview of elements you can include rather than comprehensively listing every resource. If you find something not mentioned, swing by to contribute!

<a id="frameworks"></a>

## 33.2 Frameworks

The easiest way to get an instant design lift is to use a premade design framework. There are a lot of these, so you should curate a short list of frameworks you like - your “toolkit” of sparking joy.

You should use different frameworks based on your usecase. I split them into “heavy”, “drop-in”, and CSS resets. Here are a short list of them for you to check out:

- **Heavy** (offering a lot of components, requiring a steeper learning curve): [Bootstrap](https://getbootstrap.com/) (popular but overused), [Foundation](https://get.foundation/sites/docs/), [Blaze UI](https://www.blazeui.com/), [PatternFly](https://www.patternfly.org/v4/documentation/), [UIKit](https://getuikit.com/docs/introduction), [Weightless](https://weightless.dev/elements/checkbox). These often have framework-specific ports, including [ReactStrap](https://reactstrap.github.io/) and [Material-UI](https://material-ui.com/)
- **Drop-in CSS** (CSS only, “light” and often “fun” frameworks).
  - Serious: [Spectre.css](https://picturepan2.github.io/spectre/getting-started/installation.html), [PureCSS](https://purecss.io/), [LitCSS](https://ajusa.github.io/lit/), [ScreenCSS](https://screencss.com/), [MVPCSS](https://andybrewer.github.io/mvp/), and a lot more in [the Drop-in Minimal CSS repo](https://github.com/dohliam/dropin-minimal-css)
  - Fun: [PaperCSS](https://www.getpapercss.com/) (handwriting-like css), [TerminalCSS](https://terminalcss.xyz/), [NES.css](https://nostalgic-css.github.io/NES.css/), [98.css](https://github.com/jdan/98.css)
- **Resets** (the lightest of all, just resetting default user agent styles to something just not-ugly): [Nanoreset](https://github.com/tiaanduplessis/nanoreset), [Destyle](https://nicolas-cusan.github.io/destyle.css/), [Andy Bell](https://hankchizljaw.com/wrote/a-modern-css-reset/), [Normalize.css](http://necolas.github.io/normalize.css/)

If you’re doing a Demo, the Fun frameworks can be really easy wins. The popularity of handwriting styles have led to [XKCD-inspired charting](https://timqian.com/chart.xkcd/) and [Graphics](https://roughjs.com/). Who doesn’t smile when looking at a demo like this!

![Sketch-style user-interface examples showing five irregular border treatments, colored semantic buttons, text fields, a checkbox, select menu, text area, radio buttons, and a submit button.](../images/file31.png)

*Sketchy UI component examples*

Many vendors like [Creative Tim](https://creative-tim.com) and [Tailwind UI](https://tailwindui.com/components) offer free and premium custom styled components that you can explore as well.

<a id="layout"></a>

## 33.3 Layout

If you need more control than the frameworks give you, you will need to learn some basics of design.

The most immediate impact you can have here is to **add more spacing** - developers as a rule tend to like information crammed together, so we need to space things out a little more than we are comfortable for general audience reading. Also consider standardizing the vertical “rhythm” in your site. For example, you can restrict yourself to a small set of css variables that are 0.5x, 0.75x, 1x, 2x, and 3x a given base size (say `1em` or `16px`). Because [margin collapsing](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Box_Model/Mastering_margin_collapsing) can be hard to manage, use [single-direction margin declarations](https://csswizardry.com/2012/06/single-direction-margin-declarations/) to simplify your rulesets.

Next, you should be familiar with the simple CSS incantations that make common layout paradigms - [CSSLayout](https://csslayout.io/patterns) and [Every Layout](https://every-layout.dev/) are the definitive resources you can use. In particular, the [Holy Grail](https://csslayout.io/patterns/holy-grail) layout is so named because it is so common for apps and sites.

When you have laid out all your images and elements, consider the number of “lines” that are created in your design. You should try to make elements across your page line up as much as possible. This is [a lot easier to do](https://css-tricks.com/international-box-sizing-awareness-day/) if you set `box-sizing: border-box` to make your layout include padding and border.

For a deeper discussion of alignment, symmetry, anchoring, and other great layout techniques to draw the eye, [check Sarah Drasner’s Design for Developers workshop](https://github.com/sdras/design-for-developers/blob/master/slides-pdf/Des4Dev2.pdf).

<a id="typography"></a>

## 33.4 Typography

The standard advice is to use either the [System Font Stack](https://css-tricks.com/snippets/css/system-font-stack/) - built-in device fonts that are faster because no download is needed - or a maximum of two custom fonts - one for headers and one for body text. [Canva’s Font Combinations app](https://www.canva.com/font-combinations/) and [Google Fonts](https://fonts.google.com/) can suggest pairings for you.

Font selection is a rabbit hole and a discipline unto itself - just remember that the high level goal is to pick based on the personality you are trying to convey:

- **Elegant/Classic**: serif like [`Freight Text`](https://fonts.adobe.com/fonts/freight-text)
- **Playful**: rounded sans serif like [`Proxima Soft`](https://fonts.adobe.com/fonts/proxima-soft) or a [Handwritten font](https://www.urbanfonts.com/fonts/handwritten-fonts.htm)
- **Plain/Safe**: neutral sans serif like [`Freight Sans`](https://fonts.adobe.com/fonts/freight-sans)

Don’t forget that you can also make your fonts responsive, using the [`font-size: calc(1rem + 2px + ((100vw - 550px) / 250))`](https://twitter.com/Kikobeats/status/1093620157912616966) trick.

<a id="color-palette"></a>

## 33.5 Color Palette

Having a constrained color palette can help you keep a consistent brand identity and instil personality too.

Pick a primary “accent” or “highlight” color to match your personality:

- **Blue**: safe, familiar
- **Gold**: expensive, sophisticated
- **Pink**: fun, not so serious

You can blend that color with a grey for secondary content, and lighter grey for tertiary content.

Don’t use system defaults for colors, they tend to be too harsh. An example Blue palette:

- Black: `#1d1d1d`
- Purple: `#b066ff`
- Blue: `#203447`
- Light Blue: `#1f4662`
- Blue2: `#1C2F40`
- Yellow: `#ffc600`
- Pink: `#EB4471`
- White: `#d7d7d7`

There are dozens of free color picking tools like [Adobe Color](https://color.adobe.com/create), [Coolors](https://coolors.co/) and [FlatUI](https://flatuicolors.com/) that you can use to settle on yours.

Two special notes for Sparking Joy with colors:

- Take care to ensure that your color contrasts [meet accessibility guidelines](https://webaim.org/resources/contrastchecker/) - as a rule, dark text on light background passes more easily than vice versa
- Using CSS Variables for every color helps you implement [Dark Mode](https://darkmodedesign.xyz/) easily, which many users enjoy. Plan ahead - instead of using variables like `--black` or `--blue` in your code, you should use something “semantic” like `--text-color` or `--link-color` so that it makes more sense swapping out colors for Dark mode.

<a id="backgrounds"></a>

## 33.6 Backgrounds

Interesting backgrounds can give a lot of texture and inspirational feel to your work. Use them judiciously - it doesn’t help to have a distracting background when the user should be looking in the foreground!

Gradients only require a few lines of CSS, so have great performance. You can generate good background gradients with free tools like [WebGradients](https://webgradients.com), [UI Gradients](https://uigradients.com/#Petrichor), and [Gradient Animator](https://www.gradient-animator.com/).

If you want to get a little more interesting, you can use [more CSS](https://leaverou.github.io/css3patterns/), [tesselating icons](http://www.heropatterns.com/) or [subtle textures](https://www.transparenttextures.com/).

Marketing pages should grab attention. You can use something like Bootstrap’s Jumbotron or a [Hero Generator](https://hero-generator.netlify.app/), together with free stock photos from [Unsplash](http://unsplash.com/) or [Pexels](https://pexels.com) to add instant visual interest.

<a id="icons-and-illustrations"></a>

## 33.7 Icons and Illustrations

On the smaller end of the scale, having a consistent icon set that you are comfortable with can help you use iconography to convey intent rather than using text. [FontAwesome](https://fontawesome.com/) is best known, but both paid options like [Shape.so](http://shape.so/) and [Streamline Icons](https://streamlineicons.com/), as well as great free alternatives, like [The Noun Project](https://thenounproject.com/) and [CSS.GG](https://css.gg/), will be helpful in various scenarios.

On the larger end of the scale, you can draw on free illustration resources for your marketing pages and empty states. [Undraw](https://undraw.co/), [Humaaans](https://www.humaaans.com/) and [Ouch!](https://icons8.com/ouch/) are just a few examples of all the amazing free illustrations out there for your demos. [LottieFiles](https://lottiefiles.com/) offer *animated* illustrations.

For doing your own graphics, [Canva](https://www.canva.com/) and [Snappa](https://snappa.com/) are the market leading free tools for non-designers to do basic graphic design.

<a id="animations-and-video"></a>

## 33.8 Animations and Video

Animations can be very involved if you want to do them well - dedicated tools like [Svgator](https://www.svgator.com/) and [Greensock](https://greensock.com/) need dedicated study to create custom animations.

If you don’t have the time, you can grab animations off the shelf for everything from loading spinners ([CSSFX](https://cssfx.netlify.com/) and [SpinKit](https://tobiasahlin.com/spinkit/)) to buttons ([Animista](http://animista.net) and [Animate.css](https://animate.style/)). In general, you want to **animate state changes**, so that you guide your user’s eyes smoothly to the next state.

If you need more firepower in video form, video makers like [Animoto](https://animoto.com/), [Biteable](https://biteable.com/) and [Powtoon](https://powtoon.com) are there to help.

<a id="easter-eggs"></a>

## 33.9 Easter Eggs

You can add even more delight by rewarding users in surprising ways:

- [Josh W. Comeau’s useSound](https://joshwcomeau.com/react/announcing-use-sound-react-hook/) helps you makes apps you can hear
- [React-Rewards](https://github.com/thedevelobear/react-rewards) help you add microinteractions that reward success
- Canvas based interactive visualization in 2D with [Processing](http://processingjs.org/) or [D3](https://d3js.org/), or in 3D with [Three.js](https://threejs.org/) (with great React demos in [`react-three-fiber`](https://github.com/react-spring/react-three-fiber))
- [Konami Codes](https://github.com/snaptortoise/konami-js) are popular easter eggs - [GenieJS](https://github.com/kentcdodds/genie) is a more general keybinding library
- [Clippy.js](https://www.smore.com/clippy-js) to add a little virtual assistant for your site

The **Nostalgia** category in general is a very ripe field for sparking joy. Clones of old [Windows](https://winmine-exe.now.sh/) and [iPods](https://www.reddit.com/r/reactjs/comments/ek181n/i_built_an_ipod_classic_using_react_hooks_styled/) regularly rank well on Reddit.

<a id="learning-design"></a>

## 33.10 Learning Design

Having put off actually learning design as much as possible, you can finally dive into the many great “Design for Developers” resources out there. Here are the canonical, extremely well known resources you should check out:

- [7 Practical Tips for Cheating at Design](https://medium.com/refactoring-ui/7-practical-tips-for-cheating-at-design-40c736799886) by Adam Wathan & Steve Schoger (who also wrote [Refactoring UI](http://refactoringui.com/) in book form)
- [7 Rules for Creating Gorgeous UI](https://medium.com/@erikdkennedy/7-rules-for-creating-gorgeous-ui-part-1-559d4e805cda) by Erik Kennedy (who also teaches [Learn UI Design](https://learnui.design/))
- [Design for Developers Frontend Masters Workshop](https://frontendmasters.com/courses/design-for-developers/) by Sarah Drasner (with [repo here](https://github.com/sdras/design-for-developers))
- [Degreeless Design](https://www.degreeless.design/#basics) by [Tregg Frank](https://twitter.com/treggify)

Nothing will beat practice by following the popular design inspiration sites like [Dribbble](https://dribbble.com/), [CollectUI](https://collectui.com/) and [Codrops](https://tympanus.net/codrops/2019/06/04/inspirational-websites-roundup-5/) to hone your skill.

Good luck, and don’t forget to check out [the `spark-joy` repo](https://github.com/sw-yx/spark-joy) for even more resources!

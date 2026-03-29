from django.db import models
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.fields import StreamField
from wagtail import blocks
from wagtail.search import index
from wagtail.images.blocks import ImageChooserBlock

class HeroSlideBlock(blocks.StructBlock):
    tab_name = blocks.CharBlock(
        required=True, 
        help_text="Text for the bottom tab (e.g., 'Enterprise Compute')"
    )
    title = blocks.CharBlock(required=True)
    subtitle = blocks.TextBlock(required=True)
    cta_text = blocks.CharBlock(default="Get a Quote")
    image = ImageChooserBlock(required=True)

class ServiceBlock(blocks.StructBlock):
    title = blocks.CharBlock(required=True)
    # Added the short benefit field for the new hover card design
    short_benefit = blocks.CharBlock(
        required=True, 
        help_text="Short sub-benefit description (e.g., 'Craft a cloud strategy that delivers value.')"
    )
    description = blocks.TextBlock(required=True)
    icon = blocks.CharBlock(required=False, help_text="Lucide icon name (e.g., 'cpu', 'shield', 'cloud')")

class HomePage(Page):
    # --- Hero Section Fields ---
    hero_slides = StreamField([
        ('slide', HeroSlideBlock()),
    ], use_json_field=True, blank=True, max_num=4)

    # --- Expertise Section Fields ---
    expertise_title = models.CharField(
        max_length=255,
        default="Integrated ICT Solutions",
        help_text="Large heading for the expertise section"
    )
    expertise_subtitle = models.TextField(
        default="Delivering excellence across your digital landscape.",
        help_text="Description text next to the expertise heading"
    )

    # --- Vendor/Partner Section Fields ---
    vendor_label = models.CharField(
        max_length=255,
        default="Strategic Partners & Vendors",
        help_text="Small text above the moving vendor logos"
    )

    # --- Services StreamField ---
    services = StreamField([
        ('service', ServiceBlock()),
    ], use_json_field=True, blank=True)

    # --- Admin Layout ---
    content_panels = Page.content_panels + [
        FieldPanel('hero_slides', heading="Hero Slider Settings"),

        MultiFieldPanel([
            FieldPanel('expertise_title'),
            FieldPanel('expertise_subtitle'),
        ], heading="Expertise Section Settings"),

        MultiFieldPanel([
            FieldPanel('vendor_label'),
        ], heading="Partner Marquee Settings"),

        FieldPanel('services'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('hero_slides'),
        index.SearchField('expertise_title'),
        index.SearchField('expertise_subtitle'),
        index.SearchField('services'), 
    ]

    # Add this below your HomePage model in models.py

class ServicesPage(Page):
    # --- Hero Section ---
    hero_title = models.CharField(
        max_length=255, 
        help_text="Main heading for the services page (e.g., 'Our Services')"
    )
    hero_subtitle = models.TextField(
        blank=True, 
        help_text="Sub-heading below the title"
    )

    # --- Services Grid ---
    # We are reusing the exact same ServiceBlock from your HomePage!
    services = StreamField([
        ('service', ServiceBlock()),
    ], use_json_field=True, blank=True)

    # --- Bottom CTA Section ---
    cta_title = models.CharField(
        max_length=255, 
        blank=True,
        help_text="Call to action title at the bottom (e.g., 'Ready to transform your IT?')"
    )
    cta_button_text = models.CharField(
        max_length=50, 
        blank=True,
        help_text="Text for the contact button"
    )

    # --- Admin Layout ---
    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel('hero_title'),
            FieldPanel('hero_subtitle'),
        ], heading="Hero Section"),
        
        FieldPanel('services', heading="Services List"),
        
        MultiFieldPanel([
            FieldPanel('cta_title'),
            FieldPanel('cta_button_text'),
        ], heading="Bottom Call to Action"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('hero_title'),
        index.SearchField('hero_subtitle'),
        index.SearchField('services'),
    ]
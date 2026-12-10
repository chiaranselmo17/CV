import numpy as np
import sys,os
import json

papers = {}
submitted = True
published = True
proceedings = True
others = True

talks  = {}
conferences= True
seminars = True
lectures = True
posters = True
outreach = True

group  = {}
fellowships = True
postdocs = True
phd = True
msc = True
bsc = True


if submitted:

    papers['submitted'] = {}
    papers['submitted']['label'] = 'Submitted papers'
    papers['submitted']['data'] = []

    papers['submitted']['data'].append({
        "title":    "Population inference of eccentric binary black holes using asymptotic constants of motion",
        "author":   "C. Anselmo, G. Fumagalli, D. Gerosa",
        "journal":  "",
        "link":     "",
        "arxiv":    "arXiv:2611.15738 [gr-qc]",
        "ads":      "2026arXiv261115738A",
        "inspire":  "",
        "more":     ""
        })


if published:
    papers['published'] = {}
    papers['published']['label'] = 'Papers published in major peer-reviewed journals'
    papers['published']['data'] = []

   
    papers['published']['data'].append({
        "title":    "Black-hole ringdown with templates capturing spin precession: a reanalysis of GW190521",
        "author":   "C. Anselmo, C. Pacilio, D. Gerosa",
        "journal":  "\prd 113 (2026) 124047",
        "link":     "https://journals.aps.org/prd/abstract/10.1103/52cd-81m5",
        "arxiv":    "arXiv:2512.05193 [gr-qc]",
        "ads":      "2026PhRvD.113l4047A",
        "inspire":  "Anselmo:2025ehx",
        "more":     ""
        })


if proceedings:
    papers['proceedings'] = {}
    papers['proceedings']['label'] = 'Other publications (white papers, proceedings, etc.)'
    papers['proceedings']['data'] = []

if others:
    papers['others'] = {}
    papers['others']['label'] = ''
    papers['others']['data'] = []

if conferences:
    talks['conferences'] = {}
    talks['conferences']['label'] = 'Talks at conferences'
    talks['conferences']['data'] = []

    talks['conferences']['data'].append({
        "title":    "Quasi normal mode detectability by future space detectors",
        "what":     "Lunar Gravitational-Wave Antenna Workshop",
        "where":    "Rome, Italy",
        "when":     "Oct 2024",
        "invited":  False,
        "more":     ""
        })

    talks['conferences']['data'].append({
        "title":    "Ringdown analysis with simulation-based inference",
        "what":     "Theoretical Horizons in Unraveling Relativity, Astrophysics, and Mergers (THURAM)",
        "where":    "L'Aquila, Italy",
        "when":     "May 2025",
        "invited":  False,
        "more":     ""
        })
    
    talks['conferences']['data'].append({
        "title":    "Improved gravitational wave parameter estimation with SBI and secondary mode marginalization",
        "what":     "AIslands 2025: Bute",
        "where":    "Rothesay, Isle of Bute, Scotland",
        "when":     "May 2025",
        "invited":  False,
        "more":     ""
        })

    talks['conferences']['data'].append({
        "title":    "Ringdown analysis of GW190521 with simulation-based inference",
        "what":     "SIGRAV",
        "where":    "Milan, Italy",
        "when":     "Sep 2025",
        "invited":  False,
        "more":     ""
        })

    talks['conferences']['data'].append({
        "title":    "Chasing evidence of spin precession in the ringdown: a fresh look at GW190521",
        "what":     "TEONGRAV workshop",
        "where":    "Pisa, Italy",
        "when":     "Jan 2026",
        "invited":  False,
        "more":     ""
        })
    
    talks['conferences']['data'].append({
        "title":    "Can we 'patch' eccentricity onto precessing QNM amplitudes?",
        "what":     "Ringdown in Lisbon workshop",
        "where":    "Lisbon, Italy",
        "when":     "Oct 2026",
        "invited":  True,
        "more":     ""
        })

    talks['conferences']['data'].append({
        "title":    "Population inference of eccentric binary black holes using asymptotic constants of motion",
        "what":     "RESCEU-NBIA workshop on gravitational-wave sources",
        "where":    "Tokyo, Japan",
        "when":     "Nov 2026",
        "invited":  False,
        "more":     ""
        })
    



if seminars:
    talks['seminars'] = {}
    talks['seminars']['label'] = 'Talks at department seminars'
    talks['seminars']['data'] = []

    talks['seminars']['data'].append({
        "title":    "Two complementary approaches to gravitational-wave data analysis",
        "what":     "TAPIR seminar",
        "where":    "Caltech, California, USA",
        "when":     "May 2026",
        "invited":  True,
        "more":     ""
        })



if lectures:
    talks['lectures'] = {}
    talks['lectures']['label'] = 'Lectures at PhD schools'
    talks['lectures']['data'] = []


if posters:
    talks['posters'] = {}
    talks['posters']['label'] = 'Posters at conferences'
    talks['posters']['data'] = []

    talks['posters']['data'].append({
        "title":    "Ringdown analysis with SBI and secondary mode marginalization",
        "what":    "European AI for Fundamental Physics Conference (EuCAIFCon) 2025",
        "where":    "Cagliari, Italy",
        "when":     "Jun 2025",
        "invited":  False,
        "more":     ""
        })

    talks['posters']['data'].append({
        "title":    "Ringdown analysis with SBI and secondary mode marginalization",
        "what":    "GR24 and Amaldi16",
        "where":    "Glasgow, UK",
        "when":     "Jul 2025",
        "invited":  False,
        "more":     ""
        })


if outreach:
    talks['outreach'] = {}
    talks['outreach']['label'] = 'Outreach talks'
    talks['outreach']['data'] = []


if fellowships:

    group['fellowships'] = {}
    group['fellowships']['labelshort'] = 'Postdoc fellowships'
    group['fellowships']['labellong'] = 'Postdoc external fellowship sponsor'
    group['fellowships']['data'] = []

    
if postdocs:
    group['postdocs'] = {}
    group['postdocs']['labelshort'] = 'Postdocs (hired)'
    group['postdocs']['labellong'] = 'Hired postdocs'
    group['postdocs']['data'] = []
    
 
if phd:
    group['phd'] = {}
    group['phd']['labelshort'] = 'PhD students'
    group['phd']['labellong'] = 'PhD student supervisor'
    group['phd']['data'] = []


if msc:
    group['msc'] = {}
    group['msc']['labelshort'] = 'MSc students'
    group['msc']['labellong'] = 'MSc student mentoring'
    group['msc']['data'] = []


if bsc:
    group['bsc'] = {}
    group['bsc']['labelshort'] = 'BSc students'
    group['bsc']['labellong'] = 'BSc student projects'
    group['bsc']['data'] = []

    group['bsc']['data'].append({
        "name":     "Niccolò Negro Pet",
        "where":    "Milano-Bicocca",
        "what":     "BSc thesis",
        "year":     "2026",
        "current":  True
        })

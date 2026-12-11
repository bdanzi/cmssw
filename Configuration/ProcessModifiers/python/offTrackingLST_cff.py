import FWCore.ParameterSet.Config as cms

# This modifier enables LST (Phase-2 line segment tracking) in the offline reconstruction only.
# It is enabled by the Phase-2 era; trackingLST enables LST at HLT and offline.
offTrackingLST = cms.Modifier()

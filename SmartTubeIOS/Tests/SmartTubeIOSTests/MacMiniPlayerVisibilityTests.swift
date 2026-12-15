#if os(macOS)
import Testing
@testable import SmartTubeIOS

@MainActor
@Suite("Mac compact video surface ownership")
struct MacMiniPlayerVisibilityTests {
    @Test("Only a loaded mini-player without either PiP mode may be visible")
    func exclusiveVisibility() {
        for hasVideo in [false, true] {
            for isMini in [false, true] {
                for appPiP in [false, true] {
                    for nativePiP in [false, true] {
                        let visible = MacPlayerCoordinator.showsInAppMiniPlayer(
                            hasVideo: hasVideo, isMiniPresentation: isMini,
                            appPiPActive: appPiP, systemPiPActive: nativePiP)
                        #expect(visible == (hasVideo && isMini && !appPiP && !nativePiP))
                    }
                }
            }
        }
    }
}
#endif

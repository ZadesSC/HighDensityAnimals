using UnityEngine;
using Verse;

namespace HighDensityAnimals
{
    [StaticConstructorOnStartup]
    public static class HighDensityAnimalsTextures
    {
        private const string CommandPath = "UI/Commands/HighDensityAnimals/";

        public static readonly Texture2D Automation = ContentFinder<Texture2D>.Get(CommandPath + "Automation");
        public static readonly Texture2D PreventDensityWaste = ContentFinder<Texture2D>.Get(CommandPath + "PreventDensityWaste");
        public static readonly Texture2D SetSpecies = ContentFinder<Texture2D>.Get(CommandPath + "SetSpecies");
        public static readonly Texture2D TargetDecrease = ContentFinder<Texture2D>.Get(CommandPath + "TargetDecrease");
        public static readonly Texture2D TargetIncrease = ContentFinder<Texture2D>.Get(CommandPath + "TargetIncrease");
        public static readonly Texture2D EjectContents = ContentFinder<Texture2D>.Get(CommandPath + "EjectContents");
    }
}
